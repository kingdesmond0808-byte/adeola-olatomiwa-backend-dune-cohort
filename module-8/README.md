# WHAT IS TORILOSHOP?

**TORILOSHOP** is a compact Django web application design, it shows a dynamic multi-page efficiency using HTTP request and response as a main focus without relying on complex files. 

## WHAT DOES IT DO?

The project showcases how to pass raw HTML text and lists directly through backend logic to create a functional multipage website experience.

## FEATURES IMPLEMENTED.
The application is structured around a few key views and clean URL mapping to allow smooth navigation between pages:

|**WEB PAGES**  |**URL MAPPING**    |**VIEWS**      |
|---------------|-------------------|---------------|
|  HOME         | ('/')             | `home`        |
|  PRODUCTS     | (`/product/`)     | `product_list`|
|  ABOUT        | (`about`)         | `about`       |

**DESCRIPTIONS** 
-- The `home` page shows the welcome banner and a short background paragrapgh about the brand.
-- The `product`page shows the listed inventorys in the products available.
-- Thw `about` page shows the core mission and values of the company

## SETUP INSTRUCTIONS. 

This is to show how a step-by-step guide on how you can setup and run your project locally. (`venv, pip install, runsever`)

-**STEP 1**
 -- You will open your terminal and type
    `python -m venv venv` or `pytghon -m venv env`
        (`venv`) This is to set a virtual environment  

-**STEP 2**
 -- Next you need to activate the environment 
    ` venv\Scripts\activate ` 
        (`\Scripts\activate`) this activate the environment (`venv`)

-**STEP 3** 
  -- We move to using `pip`
    `pip install django`
        `pip install` this is insall django

-**STEP 3** 
  -- We move to using `runserver`
    `python manage.py runserver`
      `python manage.py runserver` this run it to  the webpage

## SCREENSHOT
**HOME PAGE**
![HOMEPAGE](Screenshot/01_home_page.png)
**PRODUT PAGE**
![PRODUCTPAGE](Screenshot/02_produts_page.png)
**ABOUT PAGE**
![ABOUTPAGE](Screenshot/03_about_page.png)
**PROJECT STRUCTURE**
![PROJECT STRUCTURE](Screenshot/04_project_structure.png)

