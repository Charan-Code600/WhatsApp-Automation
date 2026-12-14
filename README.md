




<!-- ==================== ANIMATED BANNER ==================== -->


<div align="center">
  <img src="https://capsule-render.vercel.app/api?type=cylinder&color=0:0f2027,100:2c5364&height=160&section=header&text=WhatsApp%20Automation&fontSize=44&fontColor=FFB800&animation=scaleIn&fontAlignY=42&desc=Python%20%7C%20pywhatkit%20%7C%20CSV&descSize=18&descAlignY=68" width="100%"/>
</div>


<!-- ==================== Tagline ==================== -->

<div align="center">

### A command-line tool that sends WhatsApp messages through WhatsApp Web, one number at a time or in bulk from a CSV file, with timed sending, a confirmation step and a history log.

</div>


<!-- ==================== GLOWING DIVIDER ==================== -->

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12&height=4&width=1200" width="100%" />
</p>



<!-- ==================== Open to Freelance Work ==================== -->

<p align="center">
    <img src="https://img.shields.io/badge/Status-Open%20to%20Freelance%20Work-brightgreen?style=for-the-badge&labelColor=1a1a2e" />
</p>


<!-- ==================== GLOWING DIVIDER ==================== -->

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12&height=4&width=1200" width="100%" />
</p>


<!-- ==================== Badges ==================== -->

<div align="center">

# $\textsf{\color{#FFB800}{Badges}}$

</div>

<div align="center">

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-pywhatkit%20%2B%20pandas-25D366?style=for-the-badge)
![Interface](https://img.shields.io/badge/Interface-CLI-2B2B2B?style=for-the-badge&logo=gnubash&logoColor=white)
![Status](https://img.shields.io/badge/Status-Complete-FFB800?style=for-the-badge)

</div>

<!-- ==================== GLOWING DIVIDER ==================== -->

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12&height=4&width=1200" width="100%" />
</p>



<!-- ==================== Table of Contents ==================== -->

<div align="center">

#  $\textsf{\color{#FFB800}{Table of Contents}}$

</div>


<div align="center">
<table>
<tr><td align="left">



[![1 Overview](https://img.shields.io/badge/1-Overview-FFB800?style=for-the-badge&labelColor=1a1a2e)](#overview)
<br>
[![2 Demo](https://img.shields.io/badge/2-Demo-FFB800?style=for-the-badge&labelColor=1a1a2e)](#demo)
<br>
[![3 Features](https://img.shields.io/badge/3-Features-FFB800?style=for-the-badge&labelColor=1a1a2e)](#features)
<br>
[![4 Tech Stack](https://img.shields.io/badge/4-Tech%20Stack-FFB800?style=for-the-badge&labelColor=1a1a2e)](#tech-stack)
<br>
[![5 Installation](https://img.shields.io/badge/5-Installation-FFB800?style=for-the-badge&labelColor=1a1a2e)](#installation)
<br>
[![6 How to Use](https://img.shields.io/badge/6-How%20to%20Use-FFB800?style=for-the-badge&labelColor=1a1a2e)](#how-to-use)
<br>
[![7 Project Structure](https://img.shields.io/badge/7-Project%20Structure-FFB800?style=for-the-badge&labelColor=1a1a2e)](#project-structure)
<br>
[![8 Key Highlights](https://img.shields.io/badge/8-Key%20Highlights-FFB800?style=for-the-badge&labelColor=1a1a2e)](#key-highlights)
<br>
[![9 Future Improvements](https://img.shields.io/badge/9-Future%20Improvements-FFB800?style=for-the-badge&labelColor=1a1a2e)](#future-improvements)
<br>
[![10 Author](https://img.shields.io/badge/10-Author-FFB800?style=for-the-badge&labelColor=1a1a2e)](#author)


</td></tr>
</table>
</div>



<!-- ==================== GLOWING DIVIDER ==================== -->

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12&height=4&width=1200" width="100%" />
</p>


<!-- ==================== Overview ==================== -->

<a id="overview"></a>

![1 Overview](https://img.shields.io/badge/1-Overview-FFB800?style=for-the-badge&labelColor=1a1a2e)

<div align="center">

### Sending the same WhatsApp message to many people, or at a chosen time, means a lot of repeated tapping. This project does it from the terminal: you enter numbers (or load them from a CSV file), write a message, pick a time and confirm, and the program uses WhatsApp Web to send each message in turn while keeping a log of what was sent. It was built to practise using a third-party library, reading CSV files with pandas, working with time calculations and validating input.

</div>
































# 📱 WhatsApp Automation

A Python tool to send WhatsApp messages automatically — one at a time or in bulk from a CSV file — using `pywhatkit`.

## Features

- 📩 Send a message to one or more numbers manually
- 📁 Send bulk messages to contacts from a CSV file
- ✅ Confirmation prompt before sending
- ⏰ Schedule message timing (hour and minute)
- 🛡️ Automatic safety buffer — if the chosen time is too close to the current time, it's automatically pushed a couple of minutes ahead so WhatsApp Web has time to load
- 🔁 Automatic spacing between multiple messages — each contact is scheduled 2 minutes apart to avoid conflicts
- 📞 Phone number validation — numbers must include the country code (e.g. `+91...`)
- 📅 Every message is logged with date and time
- 📜 View message history
- 🗑️ Clear message history
- ⚠️ Input validation and error handling throughout (invalid numbers, invalid times, missing files are all handled safely)

## Requirements

```bash
pip install pywhatkit pandas
```

- Google Chrome (pywhatkit opens WhatsApp Web in Chrome)
- An active internet connection
- WhatsApp Web must already be logged in on that browser

## How to Run

```bash
python whatsapp_automation.py
```

## How to Use

1. Run the program.
2. Choose **1** to send a message manually, or **2** to send bulk messages from a CSV file.
3. Enter phone number(s) **with country code** (e.g. `+919876543210`) and your message.
4. Enter the hour (0-23) and minute (0-59) you'd like to send at.
   - If that time is too close to the current time, the tool automatically pushes it a couple of minutes ahead — you don't need to worry about exact timing.
5. Confirm with `yes` to send.
6. Chrome will open WhatsApp Web automatically and send the message(s) at the scheduled time.

**Note:** When sending to multiple contacts, each one is automatically scheduled 2 minutes after the previous one, so messages don't overlap or fail.

## CSV Format

For bulk messaging (Option 2), `contacts.csv` must have these exact column names:

```
Name,Number
John,+919876543210
Rahul,+919123456780
```

- `Number` must include the country code (starting with `+`).
- Rows with an invalid number format are skipped automatically, with a message telling you which one.

## Important

- Keep the browser window open until the message finishes sending — don't close it.
- Don't use your PC for a few seconds while a message is being sent (it needs the active tab).
- Works only on your local machine — this is not a cloud/server tool.

## Technologies Used

- Python
- pywhatkit
- pandas
- os
- datetime

## Author

**Charan Aade | Python Developer**


🔗 [GitHub](https://github.com/Charan-Code600)

