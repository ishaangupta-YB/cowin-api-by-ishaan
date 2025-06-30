# Co-WIN Vaccine Slot Availability Using Python and Co-WIN API
I wrote a small python script to check the availability of slots for covid-19 vaccination centers from CoWIN API in India. It **cannot** book slots automatically. The Indian Government had blocked the API for bots and crawlers.  

### Link For My [cowinapi-by-ishaan](https://pypi.org/project/cowinapi-by-ishaan/) Python Package 

# Working Site  
https://share.streamlit.io/ishaangupta-yb/cowin-vaccine-availability/main/app.py

## Co-WIN API 
Co-WIN Public APIs allow any third-party application to access certain un-restricted information, that can be shared with its users. This is limited only to read access in Co-WIN. The extent of access will be limited and in case of any misuse impacting the performance of Co-WIN solution will result in blocking any such application and entities as per the policies of MoHFW and taking any other appropriate action in accordance with law. 
The appointment availability data is cached and may be up to 5 minutes old. **Further, these APIs are subject to a rate limit of 100 API calls per 5 minutes per IP. Please consider these points while using the APIs in your application.**

# What is Python?
Python is a general-purpose programming language, so it can be used for many things. Python is used for web development, AI, machine learning, operating systems, mobile application development, and video games.

Link for downloading python - https://www.python.org/downloads/

# Update
- Added Sputnik V Vaccine

# Usage
- Clone the repository, using `git clone https://github.com/ishaangupta-YB/cowin-vaccine-availability.git`

- This scripts works with Indian IP addresses only. So disconnect your VPN if needed 

- Install all the dependencies using `pip install -r requirements.txt`

- Run this command - streamlit run app.py

- You can view your streamlit app running in your browser at http://localhost:8501  

# Demo 

https://user-images.githubusercontent.com/52467684/124367054-be79ca80-dc71-11eb-98ac-ec7f18f5cd60.mp4



# Notes
Please try not to spam the CoWin servers and try to keep a timeout between subsequent requests if you are polling at a fixed interval.

# License 
[Apache License 2.0](https://github.com/ishaangupta-YB/cowin-vaccine-availability/blob/main/LICENSE)
