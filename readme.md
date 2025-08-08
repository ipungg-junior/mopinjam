# mopinjam Django Project (Finance Based Application)

![Dev](https://img.shields.io/badge/Branch-stable-green) 

![Dev](https://img.shields.io/badge/Version-3.0.0-blue)

## Introduction Project

This online loan application is a web-based platform built with Django, designed to allow users to easily apply for loans and track their status. The app provides a simple, user-friendly interface where users can register, submit loan requests, and monitor progress. It offers flexible loan amounts, interest rates, and repayment terms, all while ensuring data security with encryption and authentication features. The goal of the application is to provide an efficient and secure lending solution, enabling users to access funds online without complicated procedures.


## Live server

You can see deployment web on [mopinjam.com](https://mopinjam.com)

## Tech Stack

- Python version 3.12 [download](https://python.org)
    
- Django version 4.2 [download](https://www.djangoproject.com)
    
- Pip version 24.0

- Firebase Storage (guide)(https://firebase.com)


# Setup project env and Installation
### Python env
```bash
# clone repository
git clone https://github.com/ipungg-junior/mopinjam.git

# Create python env inside repository
cd mopinjam/
python -m venv env

# activate python env
source penv/bin/activate

# install python package
pip install -r requirements.txt
```

### Project configuration
```bash
# Clone and fill project configuration  (mail server, firebase credentials and etc)
mv root_conf.json.example root_conf.json
nano root_conf.json
```

### Setting up static file and Database migrations
```bash
 # make db migrations
python manage.py makemigrations apps
python manage.py migrate apps
python manage.py migrate

 # collect static
mkdir staticfiles
python manage.py collectstatic
```

## Test and Running Web App

```bash
 # Run django web server on default port 8000
python manage.py runserver 
```

***

## Authors
#### Muhammad Thoyfur | Software Engineer

