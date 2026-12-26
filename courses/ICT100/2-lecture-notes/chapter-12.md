# Chapter 12. Safety and privacy online

**Suggested time:** 2 hours of theory and 2 hours of laboratory

## Outcomes

By the end of this chapter you will be able to:

1. make strong passwords, and keep them with a password manager;
2. turn on a second factor for important accounts;
3. see the signs of a false message, and act correctly;
4. protect your phone, your computer and your private data;
5. say what to do in the first hour after an attack or a loss.

## Opening case

Marta gets a message: "Your parcel could not be delivered. Pay a fee of 1.50 within 12 hours: parcel-service.example.pay-now.test". She is really waiting for a parcel. She types her card number and the code that arrives by SMS. One hour later 900 units of money are gone.

Marta is not stupid. The message came at the right moment, it was in a hurry, and the amount was small.

**Discuss:** Which three signs could have warned her? What must she do in the next ten minutes?

## 1. What do we protect?

| Thing | If it is lost |
|---|---|
| Money and accounts | Theft |
| Files and photos | Years of work are gone |
| Private information | Shame, pressure, false loans in your name |
| Your name and voice | Friends are cheated with your account |
| Data of other people | Patients, students and customers are harmed. You may break the law |

Most attacks do not break the computer. They **talk to a person**. This is called **social engineering**.

The American security agency CISA gives four simple habits that stop most of the harm: **strong passwords with a password manager, a second factor, seeing and reporting false messages, and updates.**

## 2. Passwords

![Length makes a password strong. Eight small letters give about 200 thousand million choices. Five random words and fifteen random letters give many million times more. The bars are not to scale.](../../../img/cs12-password.svg)

A computer can try a very large number of passwords each second. So **length** is more important than strange signs.

The standard of NIST (SP 800-63B-4, 2025) gives advice for services:

- at least **15 characters** when the password is the only protection;
- no forced mixture of signs, and no forced change every few months. A change is needed when there is a sign that somebody knows it;
- known bad passwords are refused;
- long passwords and password managers are allowed.

| Weak | Why | Better |
|---|---|---|
| `Password123!` | On every list of attackers | A phrase of four or more random words |
| Your child's name and year | On your social media | Words that have no link with you |
| The same good password for ten sites | One site is robbed, and all ten are open | A different one for each account |

*How to make a phrase:* open a book at five random pages, and take one word from each: `river-candle-orange-window-seven`. It has 32 characters and is easy to remember. **Do not use this example. Make your own.**

### Password manager

A **password manager** is a safe for passwords. You remember one long phrase, and it makes and remembers the others. Bitwarden and KeePassXC are free examples, and browsers have one too. It has another advantage: it does not fill in the password on a false site, because the address is different.

If you use paper, keep it at home in a safe place. Never put it on the screen or under the keyboard.

**Nobody honest asks for your password.** Not the bank, not the university, and not the technician.

## 3. The second factor

![Two different kinds of proof. Something you know, something you have, and something you are. Two different kinds together are strong. Two passwords are not two kinds.](../../../img/cs12-factor.svg)

| Factor | Example |
|---|---|
| Something that you **know** | Password, PIN |
| Something that you **have** | Phone, security key, card |
| Something that you **are** | Fingerprint, face |

**Multi-factor authentication (MFA)** needs two different kinds. A thief with only your password stays outside.

- A security key or a **passkey** is the strongest. It works only with the right site.
- An app that shows codes is good.
- A code by SMS is weaker, but much better than nothing.

**The code is like the key of your house. Never tell it to anybody**, also when the caller says that he is from the bank. If you get a code or a question "Is this you?" and you did nothing, say **no** and change the password.

Turn it on **first for your email**. With your email, a thief can set new passwords for all your other accounts. Save the emergency codes on paper.

## 4. False messages

**Phishing** is a false message that wants your password, your money or a click. It comes by email, SMS, chat, telephone or a QR code.

![The signs of a false message. A message about a parcel with its signs: hurry and a small amount, the owner of the address is pay-now.test, and it asks for card number and code. Four steps: stop, check, report, delete.](../../../img/cs12-phish.svg)

| Sign | Example |
|---|---|
| Hurry or fear | "Your account will be closed today" |
| Too good | "You have won a phone" |
| Strange address | `support@bank.example.help-now.test` |
| Asks for secrets | Password, code, card number, PIN |
| Unusual way to pay | Gift cards, crypto money, a new account number |
| Known person, strange request | "Mum, I have a new number. Send money" |

In the past, many false messages had bad language. Now AI tools write them without mistakes, and they can copy a voice. **So good language proves nothing.**

### What to do

1. **Stop.** Do not click, and do not answer.
2. **Check by another way.** Open the site of the bank by yourself, or call the number on your card. Never use the number in the message.
3. **Report it** to your service, your office or the provider.
4. **Delete it.**

For a family, agree on a secret question. If a voice asks for money, ask the question.

## 5. Protect the device

- **Update** the system and the apps. Turn on automatic updates.
- **Lock** the screen with a PIN of six or more digits, a password or a fingerprint.
- Take apps only from the official store or the maker. Look at the **permissions**. Why does a torch need your contacts?
- Turn on the function that finds or empties a lost phone.
- Use the security program of your system, and leave it on. Two antivirus programs at the same time disturb each other.
- Do not put in an unknown memory stick.
- Public Wi-Fi: use only sites with https. Do your banking with mobile data if you can.
- **Backup** with the 3-2-1 rule (chapter 2).

**Ransomware** locks your files and asks for money. Payment does not always bring the files back. A backup that is not connected does.

## 6. Privacy

What you put on the internet can stay there for ever, also after you delete it. Somebody may have a copy.

Before you share, ask four questions: **Who can see it? Could it hurt me or another person in five years? Do I have permission? Does it show where I live or where I am now?**

- Set your accounts to "friends only", and check the list of friends.
- Photos can hold the place where they were taken. Turn it off in the camera.
- Ask parents before you show their child. Ask your own children too.
- Use a second email address for shops and games.
- If somebody threatens to show private pictures: do not pay, do not send more, save the messages, and tell a person whom you trust. Report it to the platform and to the police or a help service. **The guilt lies with the person who threatens and not with you.**

### Data of other people

At work you will see data of patients, students or customers. Collect little, keep it locked, share it only with people who need it for their work, and delete it when the time is over. Many countries have a law on data protection. Find out what yours says.

## 7. The first hour after an attack

![The first hour after an attack. Four steps on a time line: stop the loss, close the door, warn people, and keep the proof.](../../../img/cs12-hour.svg)

| What happened | Do at once |
|---|---|
| You gave card data | **Call the bank and block the card.** Then change passwords |
| You gave a password | Change it, and everywhere you used the same one. Sign out all devices. Turn on MFA |
| Your account sends messages to friends | Take it back with "forgot password". Warn the friends by another way |
| The phone is lost | Lock it from another device. Call the provider to block the SIM |
| The files are locked | Take the device off the network. Do not switch off or pay before you ask the technician |
| Data of others are lost | Tell your supervisor **now**. Hiding it makes it worse |

Write down the time, take screenshots, and report it. **Do not be ashamed.** Early reports save others.

## Laboratory (2 hours)

| Activity | Time |
|---|---|
| Skill 12.1: password manager and second factor | 40 min |
| Skill 12.2: real or false? Ten messages | 30 min |
| Skill 12.3: a security check of your own phone | 30 min |
| Emergency drill: act out the first hour in groups | 20 min |

### Skill 12.1: Password manager and second factor

Use a practice account if you do not want to use your own.

1. Make a phrase of five random words with a book or with dice. Do not show it.
2. Open the password manager that your lecturer names. Set the phrase as the main password.
3. Let it make a password of 20 characters for the practice account.
4. Sign out and sign in again with the manager.
5. Turn on the second factor for the account. Save the emergency codes on paper.
6. **Critical:** do not send passwords or codes to anyone, and not to the lecturer. For the assessment, show only that it is turned on.
7. Delete the practice account at the end if you do not need it.

### Skill 12.2: Real or false?

1. Read each of the ten messages. Do not open links.
2. Mark the signs from section 4.
3. Find the owner of each address (chapter 9).
4. Decide: real, false, or check by another way.
5. Write for each one: how would you check it safely?
6. Compare with your partner. Which one was the hardest?

### Skill 12.3: A security check of your own phone

| Check | Yes | To do |
|---|---|---|
| The system has the newest update | | |
| The screen locks after one minute or less | | |
| The lost phone function is on | | |
| MFA is on for the main email | | |
| Three apps with too many permissions were corrected | | |
| Apps that I do not use were deleted | | |
| Photos and contacts have a backup | | |
| Old devices were signed out of my accounts | | |

Do at least two of the "To do" points now. Nobody has to show the screen to others.

## Common errors

- One password for everything.
- Trusting a message because the language is good.
- Giving a code to a "bank worker" on the telephone.
- Waiting until tomorrow to call the bank.
- Hiding an error at work.

## Class activity (15 minutes)

1. Which password is the best, and why? (a) `Tr0ub!` (b) `Maria2009` (c) five random words, 30 characters.
2. A caller says: "I am from the bank. A thief is in your account. Read me the code that you just got." What do you do?
3. A nurse sends a photo of a funny X-ray to her friends. The name of the patient can be read. What is wrong?
4. Your friend writes from a new number and needs money tonight. Write what you do, in two steps.
5. Put in order for Marta: change passwords, call the bank, report it, take screenshots.

*Answers:* **1.** (c). It is the longest, and it has no link with a person. (a) is too short. (b) is easy to guess. **2.** End the call. Give no code. Call the number on your card. **3.** It is private health data, shared without permission. It must be deleted, and the supervisor must be told. **4.** Call the old number or meet the friend. Send nothing before you have heard the voice and asked something that only the friend knows. **5.** Call the bank first. Then take screenshots, change passwords and report it.

## Key terms

| English | Meaning | Your language |
|---|---|---|
| Password manager | Program that makes and keeps passwords | |
| Multi-factor authentication | Sign in with two different kinds of proof | |
| Passkey | A sign-in with your device and not with a password | |
| Phishing | False message that wants secrets, money or a click | |
| Social engineering | Cheating a person to get in | |
| Malware | Harmful software | |
| Ransomware | Malware that locks files and asks for money | |
| Permission | What an app may see or do | |
| Privacy | Your right to decide who knows what about you | |

## Self-test

1. What is more important for a password: length or strange signs?
2. Why should each account have its own password?
3. For which account do you turn on the second factor first, and why?
4. What are the four steps when you get a false message?
5. You gave your card number to a false site. What do you do first?

### Answers

1. Length.
2. If one site is robbed, the others stay safe.
3. For the email, because a thief can use it to change the passwords of the other accounts.
4. Stop, check by another way, report, delete.
5. Call the bank and block the card.

## Reading

- CISA, *Secure Our World*, free at cisa.gov
- NIST (2025), *Digital Identity Guidelines: Authentication, SP 800-63B-4*, free at pages.nist.gov
- Electronic Frontier Foundation, *Surveillance Self-Defense*, free in many languages at ssd.eff.org
- GCFGlobal, *Internet Safety*, free at edu.gcfglobal.org
