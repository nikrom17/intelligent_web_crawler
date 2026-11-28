# test code to show how ypu can obtain clearbit data

import clearbit

from config import KEY_CLEARBIT

if __name__ == "__main__":
    clearbit.key = KEY_CLEARBIT

    company = clearbit.Company.find(domain='thecheeseschool.com', stream=True)

    if company is not None:
        print(company)
