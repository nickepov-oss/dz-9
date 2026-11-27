import requests
from bs4 import BeautifulSoup


class CurrencyConverter:
    def __init__(self, usd_rate: float):
        self.usd_rate = usd_rate

    def uah_to_usd(self, uah_amount: float) -> float:
        return uah_amount / self.usd_rate


def get_nbu_usd_rate() -> float:
    url = "https://bank.gov.ua/ua/markets/exchangerates"
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    table = soup.find("table", id="exchangeRates")

    for row in table.find_all("tr"):
        cells = row.find_all("td")
        if len(cells) >= 5 and cells[1].get_text(strip=True) == "USD":

            rate_text = cells[4].get_text(strip=True).replace(",", ".")
            return float(rate_text)

    raise ValueError("Could not find the USD exchange rate on the NBU website")


if __name__ == "__main__":
    try:
        usd_rate = get_nbu_usd_rate()
        converter = CurrencyConverter(usd_rate)

        print(f"Current USD exchange rate (NBU): {usd_rate:.4f} UAH")
        uah = float(input("Enter the amount in Ukrainian Hryvnia (UAH): "))

        usd = converter.uah_to_usd(uah)
        print(f"Result: {usd:.2f} USD")
    except ValueError:
        print("Error: Please enter a valid number.")
    except Exception as e:
        print(f"Error fetching the exchange rate: {e}")