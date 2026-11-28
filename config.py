import os

# Credentials come from environment variables. Never commit real values.
# LinkedIn Config
#
LINKEDIN_USER_NAME = os.environ.get('LINKEDIN_USER_NAME', '')
LINKEDIN_PSWRD = os.environ.get('LINKEDIN_PSWRD', '')
CLIENT_ID_LI = os.environ.get('CLIENT_ID_LI', '')
CLIENT_SEC_LI = os.environ.get('CLIENT_SEC_LI', '')
LINKEDIN_TOKEN = os.environ.get('LINKEDIN_TOKEN', '')

# Bing CONFIG
#
BING_SEARCH_KEY = os.environ.get('BING_SEARCH_KEY', '')
BING_API_ENDPOINT = 'https://api.cognitive.microsoft.com/bing/v7.0'
BING_SEARCH_ENDPOINTS = {
    'suggestions': f'{BING_API_ENDPOINT}/suggestions',
    'entities': f'{BING_API_ENDPOINT}/entities',
    'images': f'{BING_API_ENDPOINT}/images',
    'visualsearch': f'{BING_API_ENDPOINT}/images/visualsearch',
    'news': f'{BING_API_ENDPOINT}/news',
    'spellcheck': f'{BING_API_ENDPOINT}/spellcheck',
    'videos': f'{BING_API_ENDPOINT}/videos',
    'search': f'{BING_API_ENDPOINT}/search'
}
BING_SEARCH_MARKET_CODE = {
    'Australia/English': 'en-AU',
    'Canada/English': 'en-CA',
    'Canada/French': 'fr-CA',
    'France/French': 'fr-FR',
    'Germany/German': 'de-DE',
    'India/English': 'en-IN',
    'Italy/Italian': 'it-IT',
    'Mexico/Spanish': 'es-MX',
    'United Kingdom/English': 'en-GB',
    'United States/English': 'en-US',
    'United States/Spanish': 'es-US',
    'Spain/Spanish': 'es-ES',
    'Brazil/Portuguese': 'pt-BR'
}


# Clearbit API
#

KEY_CLEARBIT = os.environ.get('KEY_CLEARBIT', '')
