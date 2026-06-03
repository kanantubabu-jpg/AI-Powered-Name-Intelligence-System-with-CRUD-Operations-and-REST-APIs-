import requests

from config import Config

COUNTRY_NAME_MAP = {
    'US': 'United States',
    'GB': 'United Kingdom',
    'IN': 'India',
    'FR': 'France',
    'DE': 'Germany',
    'ES': 'Spain',
    'IT': 'Italy',
    'CA': 'Canada',
    'AU': 'Australia',
    'BR': 'Brazil',
    'MX': 'Mexico',
    'RU': 'Russia',
    'JP': 'Japan',
    'CN': 'China',
    'NG': 'Nigeria',
    'ZA': 'South Africa',
    'KE': 'Kenya',
    'EG': 'Egypt'
}


def get_nationality(name: str) -> str:
    if not name:
        return 'Unknown'

    try:
        response = requests.get(
            Config.NATIONALIZE_API_URL,
            params={'name': name},
            timeout=6
        )
        response.raise_for_status()
        data = response.json()
        country_info = data.get('country', [])

        if not country_info:
            return 'Unknown'

        country_code = country_info[0].get('country_id')
        return COUNTRY_NAME_MAP.get(country_code, country_code or 'Unknown')

    except requests.RequestException:
        return 'Unknown'
