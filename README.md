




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


<!-- ==================== GLOWING DIVIDER ==================== -->

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12&height=4&width=1200" width="100%" />
</p>



<!-- ==================== Demo ==================== -->

<a id="demo"></a>

![2 Demo](https://img.shields.io/badge/2-Demo-FFB800?style=for-the-badge&labelColor=1a1a2e)

<div align="center">
<i>Real output from one session: a number without a country code is rejected, the safety buffer moves a too-close time ahead, a send is cancelled, two messages are sent to the author's own number (one typed in, one from the CSV file), then the history is viewed and cleared. The first CSV attempt skipped the contact because its number had no <code>+</code>; after the CSV was fixed, the second attempt sent. Phone numbers are replaced with a fake number, and everything else is exactly as it appeared.</i>
</div>


```

           ╔══════════════════════════════════╗
           ║     WHATSAPP AUTOMATION TOOL     ║
           ╚══════════════════════════════════╝

**********************************************************

        Send Message                    Enter  →  1
        Send to CSV Contacts            Enter  →  2
        View History                    Enter  →  3
        Clear History                   Enter  →  4
        Exit                            Enter  →  5

***********************************************************


Choose: 1
How many contacts? : 1
Enter Phone Number 1 (with country code, e.g. +91...): 919876500001
❌ Invalid phone number! Must start with + and contain only digits.
❌ No valid contacts entered.

Choose: 1
How many contacts? : 1
Enter Phone Number 1 (with country code, e.g. +91...): +919876500001
Enter Message: hello
Send at Hour (0-23): 8
Send at Minute (0-59): 18
⚠️  Scheduled time is too close to now — pushing ahead for safety.
Send 1 message(s)? (yes/no): yes
In 92 Seconds WhatsApp will open and after 15 Seconds Message will be Delivered!
✅ Message 1 Scheduled for 08:19!

Choose: 1
How many contacts? : 1
Enter Phone Number 1 (with country code, e.g. +91...): +919876500001
Enter Message: hello
Send at Hour (0-23): 8
Send at Minute (0-59): 21
⚠️  Scheduled time is too close to now — pushing ahead for safety.
Send 1 message(s)? (yes/no): no
❌ Message Cancelled!

Choose: 2
Enter Message: hello
Send at Hour (0-23): 8
Send at Minute (0-59): 22
⚠️  Scheduled time is too close to now — pushing ahead for safety.
Send to 1 contact(s)? (yes/no): yes
❌ Skipped charan: invalid number format (919876500001)

Choose: 2
Enter Message: hello
Send at Hour (0-23): 8
Send at Minute (0-59): 23
⚠️  Scheduled time is too close to now — pushing ahead for safety.
Send to 1 contact(s)? (yes/no): yes
In 51 Seconds WhatsApp will open and after 15 Seconds Message will be Delivered!
✅ Message scheduled for charan at 08:23!

Choose: 3
Date: 2026-12-12 08:19:01.028909 | To: +919876500001 | Message: hello
Date: 2026-12-12 08:23:01.001358 | To: +919876500001 | Message: hello


Choose: 4
✅ History cleared!

Choose: 5
👋 Bye!
```

<!-- ==================== GLOWING DIVIDER ==================== -->

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12&height=4&width=1200" width="100%" />
</p>



<!-- ==================== Features ==================== -->

<a id="features"></a>

![3 Features](https://img.shields.io/badge/3-Features-FFB800?style=for-the-badge&labelColor=1a1a2e)



<div align="center">

| Feature | What it does |
|:--|:--|
| 📩 **Manual Messages** | Enter one or more numbers, each with its own message |
| 📁 **Bulk from CSV** | Sends one message to every contact listed in `contacts.csv` |
| ⏰ **Timed Sending** | Choose the hour and minute (today) at which sending starts |
| 🛡️ **Safety Buffer** | A time that is too close or already passed is moved about 2 minutes ahead, so WhatsApp Web has time to load |
| 🔁 **Automatic Spacing** | When there are several contacts, each message is scheduled 2 minutes after the previous one |
| ✅ **Confirmation First** | Shows how many messages will be sent and asks for `yes` before sending |
| 📞 **Number Validation** | A number must start with `+` and a country code and contain digits only. Bad CSV rows are skipped with a message |
| 📜 **History Log** | Every message is logged to `history.txt` with date and time, and can be viewed or cleared from the menu |

</div>

<!-- ==================== GLOWING DIVIDER ==================== -->

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12&height=4&width=1200" width="100%" />
</p>



<!-- ==================== Tech Stack ==================== -->

<a id="tech-stack"></a>

![4 Tech Stack](https://img.shields.io/badge/4-Tech%20Stack-FFB800?style=for-the-badge&labelColor=1a1a2e)



<div align="center">

| Layer | Technology | Used for |
|:------|:-----------|:---------|
| **Language** | ![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white) | Core logic and the command-line menu |
| **Library** | ![pywhatkit](https://img.shields.io/badge/pywhatkit-25D366?style=flat-square&logo=whatsapp&logoColor=white) | Opening WhatsApp Web and sending the message |
| **Library** | ![pandas](https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white) | Reading `contacts.csv` |
| **Standard Library** | ![Standard Library](https://img.shields.io/badge/Standard%20Library-4B8BBE?style=flat-square) | `os` for file checks, `datetime` for time calculations |
| **Storage** | ![Text and CSV](https://img.shields.io/badge/Storage-history.txt%20%7C%20contacts.csv-2B2B2B?style=flat-square) | The message log and the contact list |
| **Concepts** | Functions · Loops · Input validation · Time calculations · File handling · Exception handling | Practised throughout the program |

</div>


<!-- ==================== GLOWING DIVIDER ==================== -->

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12&height=4&width=1200" width="100%" />
</p>




<!-- ==================== Installation ==================== -->

<a id="installation"></a>

![5 Installation](https://img.shields.io/badge/5-Installation-FFB800?style=for-the-badge&labelColor=1a1a2e)

<div align="center">


**Requirements:** Python 3.x, the `pywhatkit` and `pandas` libraries, a web browser with WhatsApp Web logged in, and an internet connection.

</div>

```bash
# 1. Clone the repository
git clone https://github.com/Charan-Code600/WhatsApp-Automation.git

# 2. Open the project folder
cd WhatsApp-Automation

# 3. Install the libraries
pip install pywhatkit pandas

# 4. Run the program
python whatsapp_automation.py
```

<div align="center">

If `python` is not recognised on your system, use `python3 whatsapp_automation.py` instead.

</div>

> [!IMPORTANT]
> Before you run it, open `web.whatsapp.com` in your browser and log in by scanning the QR code. This program sends **real messages**, so test it with your own number first.

> **Note:** `pywhatkit` opens WhatsApp Web in your default browser and types into the active tab. Keep the browser open and do not use the mouse or keyboard while a message is being sent. It works only on your own computer, not on a server.



<!-- ==================== GLOWING DIVIDER ==================== -->

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12&height=4&width=1200" width="100%" />
</p>




<!-- ==================== How to Use ==================== -->

<a id="how-to-use"></a>

![6 How to Use](https://img.shields.io/badge/6-How%20to%20Use-FFB800?style=for-the-badge&labelColor=1a1a2e)

<div align="center">


| Step | What to do |
|:----:|:-----------|
| 1 | Run the program. A menu with five options appears |
| 2 | Enter `1` to type numbers and messages yourself, or `2` to send one message to everyone in `contacts.csv` |
| 3 | For option 1, enter how many contacts, then each number (with the `+` country code) and its message. For option 2, enter the message |
| 4 | Enter the hour (0-23) and minute (0-59). If that time is too close or already passed, the program moves it ahead for you |
| 5 | Confirm with `yes` (or cancel with `no`) |
| 6 | WhatsApp Web opens and each message is sent, 2 minutes apart. Do not touch the computer until it finishes |
| 7 | Enter `3` to view the history, `4` to clear it, or `5` to exit |

</div>

**Format of `contacts.csv`** (needed for option 2; you create it yourself):

```csv
Name,Number
Test User,+919876500001
Rahul Sharma,+919876500002
```

Every number must start with `+` and the country code. A row with a different format is skipped, and the program tells you which one.

> **Good to know:** Sending is scheduled for today only. A message is written to the history when the program hands it to WhatsApp Web, which does not confirm delivery.


<!-- ==================== GLOWING DIVIDER ==================== -->

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12&height=4&width=1200" width="100%" />
</p>




<!-- ==================== Project Structure ==================== -->

<a id="project-structure"></a>


![7 Project Structure](https://img.shields.io/badge/7-Project%20Structure-FFB800?style=for-the-badge&labelColor=1a1a2e)

```text
WhatsApp-Automation/
├── whatsapp_automation.py   # Main program
├── contacts.csv             # Your contact list for bulk sending (you create it, not in the repository)
├── history.txt              # Created automatically when a message is sent (not in the repository)
└── README.md                # Project documentation
```

<!-- ==================== GLOWING DIVIDER ==================== -->

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12&height=4&width=1200" width="100%" />
</p>


<!-- ==================== Key Highlights ==================== -->

<a id="key-highlights"></a>

![8 Key Highlights](https://img.shields.io/badge/8-Key%20Highlights-FFB800?style=for-the-badge&labelColor=1a1a2e)


- **Safe timing:** a time that is too close, or already past, is moved ahead automatically instead of failing
- **Confirmation before sending:** the number of messages is shown and nothing is sent without `yes`
- **Spaced messages:** each contact is scheduled 2 minutes after the previous one, so messages do not collide
- **Number checks:** only numbers with a `+` country code are accepted, and a bad CSV row is skipped with the contact's name shown
- **Full log:** every message is saved with its date, time, number and text
- **Clean inputs:** the contact count, hour and minute are asked again until they are valid


<!-- ==================== GLOWING DIVIDER ==================== -->

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12&height=4&width=1200" width="100%" />
</p>



<!-- ==================== Future Improvements ==================== -->

<a id="future-improvements"></a>

![9 Future Improvements](https://img.shields.io/badge/9-Future%20Improvements-FFB800?style=for-the-badge&labelColor=1a1a2e)


- [ ] Ask for confirmation before clearing the history
- [ ] Allow scheduling for a later date, not only today
- [ ] Personalise bulk messages with each contact's name
- [ ] Reject an empty message
- [ ] Show a clear message when `contacts.csv` is damaged or cannot be read


<!-- ==================== GLOWING DIVIDER ==================== -->

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12&height=4&width=1200" width="100%" />
</p>


<!-- ==================== Author ==================== -->

<a id="author"></a>

![10 Author](https://img.shields.io/badge/10-Author-FFB800?style=for-the-badge&labelColor=1a1a2e)

<div align="center">


## Charan Aade
Python & Data Analysis Developer

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/charanaade)
[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Charan-Code600)
[![Gmail](https://img.shields.io/badge/Gmail-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:charanade66@gmail.com)
[![Fiverr](https://img.shields.io/badge/Fiverr-1DBF73?style=for-the-badge&logo=fiverr&logoColor=white)](https://www.fiverr.com/charan_aade)
[![Upwork](https://img.shields.io/badge/Upwork-14A800?style=for-the-badge&logo=upwork&logoColor=white)](https://www.upwork.com/freelancers/~01ddc7e0a0b3bb9098)
</div>


