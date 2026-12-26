# Chapter 9. The internet, browsers and the cost of data

**Suggested time:** 2 hours of theory and 2 hours of laboratory

## Outcomes

By the end of this chapter you will be able to:

1. explain how a web page reaches your screen;
2. read a web address and say who owns the site;
3. use a browser well: tabs, bookmarks, downloads and private windows;
4. calculate how much data and time a download needs;
5. find the cause of a connection problem step by step.

## Opening case

Sami buys 2 GB of mobile data for a month. After three days it is finished. He is angry with the company. "I only watched a few short videos and read the news," he says. His sister looks at his phone. The videos play in the highest quality, and the phone saves all photos to the cloud by mobile data.

**Discuss:** What used the data? Which two settings could Sami change today?

## 1. What the internet is

The **internet** is a very large network of networks. Cables, radio masts and satellites connect the computers of the world. The **web** is one service on it: pages that you open with a browser. Email, video calls and messages are other services on the same internet.

![The journey of a web page. A question goes from the phone to the router, the provider and the server. The answer comes back in small packets. DNS changes the name into a number.](../../../img/cs09-journey.svg)

| Word | Meaning | Compare it with |
|---|---|---|
| Client | Your phone or computer that asks | A customer |
| Server | A computer that waits and answers | A shop |
| Router | The box that sends data the right way | A road crossing |
| Provider (ISP) | The company that connects you | The company that owns the road |
| IP address | The number of a device on the network | A house number |
| DNS | Changes a name into a number | A telephone book |

Data travel in small pieces, called **packets**. Each packet can take a different road. At the end your computer puts them together again.

### Not everyone is online

In 2026 about 6.3 billion people used the internet. This is 76% of the people in the world. About 2 billion were still offline. More men (79%) than women (74%) were online (ITU, *Facts and Figures 2026*). So a service that exists only on the internet leaves some people out. If you plan one, ask how the others will be served.

## 2. Wi-Fi, mobile data and Bluetooth

| Connection | Reaches | Use it for |
|---|---|---|
| Cable | As far as the cable | Steady work, large files |
| Wi-Fi | A house or an office | Daily work. Walls make it weaker |
| Mobile data | A town or a region | On the road. Often paid by the GB |
| Bluetooth | A few metres | Headphones, a mouse, small files |

**Wi-Fi is not the internet.** Your phone can be connected to the router while the router has no connection to the provider. Then you see the Wi-Fi sign, but no page opens.

## 3. Read the address

![Find the owner in the address. In the first address the owner is mybank.example. In the second one the owner is help-login.test, although the name of the bank stands in front.](../../../img/cs09-address.svg)

`https://library.example.edu/books/new`

| Part | Name | Meaning |
|---|---|---|
| `https` | Protocol | The connection is encrypted. Others on the way cannot read it |
| `library` | Subdomain | A part of the owner's site |
| `example.edu` | **Domain** | **The owner** |
| `/books/new` | Path | The page on the site |

**To find the owner, look at the end of the name, just before the first single slash /.** Read from there to the left.

| Address | Owner |
|---|---|
| `https://mail.mybank.example/login` | mybank.example |
| `https://mybank.example.help-login.test/` | **help-login.test**. It is not the bank! |

Criminals put a well-known name at the front, because people read only the beginning.

### What the lock does not say

The lock sign or `https` means that nobody on the way can read what you send. It does **not** mean that the owner is honest. A criminal can have a lock too.

## 4. Use the browser well

A **browser** shows web pages. Examples are Firefox, Chrome, Edge and Safari. Google is a search engine and not a browser.

| You want to | Keys or place |
|---|---|
| Open a new tab | Ctrl + T |
| Open a closed tab again | Ctrl + Shift + T |
| Find a word on the page | Ctrl + F |
| Load the page again | F5 or Ctrl + R |
| Save a page in the favourites | Ctrl + D |
| Make the text larger | Ctrl and + |
| See your downloads | Ctrl + J (on a Mac it differs) |

- **Bookmarks** save the address of a good page. Put them in folders, like files.
- **Cookies** are small notes that a site leaves in your browser. Some keep you signed in. Others follow you to show advertisements. You may refuse those that are not needed.
- **Cache** holds parts of pages, so that they open faster. If a page looks old or broken, empty the cache.
- A **private window** forgets the history and cookies when you close it. It does **not** make you invisible. The provider, the school and the website can still see you.

**On a shared computer:** use a private window, do not save passwords, sign out and close the window.

### Downloads

Take a program only from the site of its maker or from the official app store. A page that shouts "Your computer has 5 viruses! Download now!" is lying. Close the tab.

## 5. Data, speed and money

Speed is measured in **bits** per second, and files are measured in **bytes**. One byte has 8 bits. Small b is bit, and large B is byte.

> **time in seconds = size in megabytes × 8 ÷ speed in megabits per second**

*Example 1:* A video of 300 MB with a speed of 10 Mbps: 300 × 8 ÷ 10 = **240 seconds = 4 minutes**.

In real life it takes longer, because several people share the line.

*Example 2:* Sami's videos use about 1.5 GB each hour in high quality. He watches 20 minutes each day. In three days: 1 hour = **1.5 GB**. Only 0.5 GB of his 2 GB is left for the photos and everything else.

*Example 3:* A package of 5 GB costs 4 units of money. One GB costs 4 ÷ 5 = **0.80**. A package of 1 GB costs 1.20. The large one is cheaper for each GB, but only if you use it before it ends.

### Save data

1. Choose a lower quality for video. Listen to sound only when you do not need the picture.
2. Let photos and updates wait for Wi-Fi.
3. Download a text or a map once, and use it offline.
4. Look in the settings: which app uses the most data?
5. Turn on the data saver.

Your phone can share its connection (**hotspot**). Protect it with a password. A laptop on a hotspot thinks that it has free Wi-Fi, and it may load a large update. Set the connection as **metered**.

## 6. "The internet does not work"

![Five steps when the internet does not work. Five arrows from near to far: the page, the device, the router, the account and the provider, each with a question.](../../../img/cs09-trouble.svg)

Go from near to far:

1. **One page or all pages?** If only one page fails, the problem is there.
2. **One device or all devices?** If only yours fails, look at its Wi-Fi and flight mode.
3. Turn Wi-Fi off and on. Restart the device.
4. **Router:** are the lights on? Take out the power for 30 seconds and put it back. Ask first if others use it.
5. Paid data finished? Wrong date on the device? A wrong date stops safe pages.
6. Call the provider. Say what you have already tested.

Write down what you changed. Change **one** thing at a time.

## Laboratory (2 hours)

| Activity | Time |
|---|---|
| Skill 9.1: a tour of the browser | 40 min |
| Read ten addresses: who is the owner? | 20 min |
| Skill 9.2: measure the speed and plan a data package | 35 min |
| Trouble workshop: the lecturer makes three faults | 25 min |

### Skill 9.1: A tour of the browser

1. Open the site of your university. Read the address aloud, part by part.
2. Open three more pages in new tabs. Close one, and bring it back.
3. Find a word on a long page with Ctrl + F.
4. Make a folder for bookmarks with the name ICT100. Save three useful pages in it.
5. Open the settings for cookies. What is allowed?
6. Download a free PDF. Find it in the folder Downloads. Give it a good name, and move it to the right folder.
7. Open a private window. Sign in nowhere. Close it, and look at the history. What is missing?
8. **Critical:** if this is a shared computer, sign out of everything and close the browser.

### Skill 9.2: Measure the speed and plan a data package

1. Open a speed test that your lecturer names. It can use much data, so do it on the Wi-Fi of the laboratory.
2. Write the speed for download and upload, with the unit.
3. Calculate how long a file of 500 MB would take.
4. Open the data usage on a phone. Write the three apps that use the most.
5. A student watches 30 minutes of video each day. It needs 0.7 GB for each hour. How much is it in 30 days? (0.5 × 0.7 × 30 = 10.5 GB)
6. Compare two packages that you can buy. Calculate the price for 1 GB. Which one do you advise, and why?

## Common errors

- Calling the browser "Google".
- Thinking that the lock means "honest".
- Reading only the front of an address.
- Mixing Mb and MB. The answer is then 8 times wrong.
- Leaving an account open on a shared computer.

## Class activity (15 minutes)

1. Who owns `https://news.town.example/2026/water`? And `https://town.example.win-prize.test/water`?
2. How long does a file of 90 MB need with 6 Mbps?
3. The Wi-Fi sign is full, but no page opens, and all other phones have the same problem. Where is the fault, probably?
4. Package A: 3 GB for 3.60. Package B: 10 GB for 9. Compare the price for 1 GB. When would you still buy A?
5. A clinic wants to give appointments only through a website. What do you say?

*Answers:* **1.** town.example. The second is owned by win-prize.test. **2.** 90 × 8 ÷ 6 = 120 seconds = 2 minutes. **3.** At the router or the provider, because all devices have it. **4.** A: 1.20 for 1 GB. B: 0.90. Buy A if you use less than 3 GB before the package ends. **5.** Some people are not online. Keep the telephone and the desk too.

## Key terms

| English | Meaning | Your language |
|---|---|---|
| Internet | Network that connects the networks of the world | |
| Browser | Program that shows web pages | |
| Server | Computer that answers requests | |
| Domain | Name that shows the owner of a site | |
| Encrypted | Written in a secret form for the journey | |
| Cookie | Small note that a site leaves in the browser | |
| Download, upload | From the network to you; from you to the network | |
| Mbps | Million bits per second | |
| Router | Device that sends data the right way | |
| Hotspot | A phone that shares its connection | |

## Self-test

1. What is the difference between the internet and the web?
2. Which part of an address shows the owner?
3. What does https tell you, and what does it not tell you?
4. How long do 200 MB take with 20 Mbps?
5. What is your first question when "the internet does not work"?

### Answers

1. The internet is the network. The web is one service on it: the pages that you open with a browser.
2. The domain, at the end of the name, just before the first single slash.
3. The connection is encrypted. It does not tell you that the owner is honest.
4. 200 × 8 ÷ 20 = 80 seconds.
5. Is it one page or all pages? Then: is it one device or all devices?

## Reading

- ITU, *Measuring digital development: Facts and Figures 2026*, free at itu.int
- Mozilla, *How does the Internet work?*, free at developer.mozilla.org
- GCFGlobal, *Internet Basics*, free at edu.gcfglobal.org
