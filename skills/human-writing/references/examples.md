# Before and after, across formats

Seven pairs: a LinkedIn post by a person, a LinkedIn Page post, an X post, an Instagram caption, a short email, a Turkish LinkedIn post, and a rewrite for a writer whose own posts use dashes and emoji. `linkedin.md` has three more LinkedIn pairs and `rewrite-process.md` walks through one step by step.

Every Before is a generated draft. Every After keeps all of its facts and adds none, and passes `scripts/copy_lint.py` with zero blocking findings (the last one with `--samples`, as shown). The notes under each pair list what was cut on purpose.

## 1. LinkedIn, a person

Facts: two years of founder-led sales; first salesperson hired; the founder expected 10 closed deals in her first 90 days; she closed 4; the founder's conclusion that buyers were paying for access to the founder; for her first month on any account, they now do every call together.

Before:
```
Hiring your first salesperson is a pivotal moment for any startup. 🚀

After 2 years of founder-led sales, I finally did it.

My expectations? 10 deals in her first 90 days.

Reality? She closed 4.

Here's what I learned:

It's not about the salesperson. It's about the founder.

Buyers weren't buying our product. They were buying access to me.

So now, for her first month on any account, we do every call together.

Founder-led sales doesn't end. It evolves. 💡

What would you add? 👇
```

After:
```
After two years of doing all our sales myself, I hired our first salesperson. I expected 10 closed deals in her first 90 days. She closed 4.

Our buyers had been paying for access to me. For her first month on any account, we now do every call together.
```

Notes: 253 characters, and the whole finding fits in the first 140. The founder's conclusion stays at full strength, stated as a fact instead of a contrast. Cut: the claim about how big a moment hiring is, the moral, the generic question.

## 2. LinkedIn, a company Page

Facts: hiring a senior backend engineer; the company builds logistics software; team of six engineers; Python and Postgres; fully remote within EU time zones; €75k to €90k plus equity; three-step interview finished within two weeks.

Before:
```
🚀 WE'RE HIRING! 🚀

Are you a passionate backend engineer who thrives in a fast-paced environment? Do you want to be part of an exciting journey to revolutionize logistics?

Look no further! 👀

We're looking for a Senior Backend Engineer to join our world-class team of 6 engineers.

✅ Python & Postgres
✅ Fully remote (EU time zones)
✅ €75k–€90k + equity
✅ 3-step interview process, done in 2 weeks

This is more than a job — it's a chance to make a real impact.

Tag someone who'd be perfect for this! 👇

#hiring #backend #python #remotejobs #startups
```

After:
```
We're hiring a senior backend engineer for our logistics software. You'd join a team of six engineers working in Python and Postgres.

The role is fully remote within EU time zones and pays €75k to €90k plus equity. The interview has three steps, and we finish it within two weeks.
```

Notes: 281 characters in the Page's "we". Salary, stack, location and process are what a candidate checks first, so they lead. Cut: the questions to an imagined reader, the inflated claims about the team and the industry, the impact line, the request to tag. A link to the job ad would go at the end.

## 3. X post

Facts: the writer's view that most startups who think they have a growth problem have a retention problem; monthly churn cut from 6% to 3.5%; by calling every customer who downgraded within 24 hours.

Before:
```
🧵 Unpopular opinion: Most startups think they have a growth problem. They actually have a retention problem.

We cut churn from 6% to 3.5% a month by doing one thing: calling every customer who downgraded within 24 hours.

Simple as that. 📈

Thoughts? 👇
```

After:
```
Most startups that think they have a growth problem have a retention problem. We cut monthly churn from 6% to 3.5% by calling every customer who downgraded within 24 hours.
```

Notes: 172 characters, under X's 280. The opinion stays as one sentence with the evidence right behind it. Cut: the thread emoji with no thread, the label announcing an opinion, the closer and the generic question.

## 4. Instagram caption

Facts: new single-origin coffee from Huila, Colombia; washed process; notes of red apple and a sweet panela finish; first batch of 120 bags; 250g for €14; roasted every Tuesday, shipped every Wednesday.

Before:
```
☕✨ Elevate your morning ritual! ✨☕

Introducing our stunning new single origin from Huila, Colombia 🇨🇴 — a truly breathtaking cup that will take your taste buds on a journey.

🍎 Notes of red apple
🍯 Sweet panela finish
💧 Washed process

Only 120 bags in this first batch, so don't miss out! 🔥

250g for €14. Roasted every Tuesday, shipped every Wednesday.

Tag a coffee lover who needs this! 👇

#coffee #specialtycoffee #singleorigin #coffeelover #colombia #morningritual #coffeetime
```

After:
```
New on the shelf: a washed single origin from Huila, Colombia. In the cup we get red apple first and a panela sweetness at the end.

The first batch is 120 bags of 250g, €14 each. We roast on Tuesdays and ship on Wednesdays.

#specialtycoffee #colombia
```

Notes: the caption supports the photo, so it says what the photo can't: origin, taste, price, schedule. Two of the seven hashtags stayed because they name the topic. Drop them too if the brand's own posts use none. Cut: the sales adjectives, the line about taste buds, the urgency line and the tag request.

## 5. A short email

Facts: the Team plan goes from $49 to $59 a month on March 1; the customer, Sarah, has been a customer since 2022 and keeps her current price until June 1; the sender is Dana from the customer team.

Before:
```
Subject: Exciting Updates to Your Plan! 🎉

Hi Sarah,

I hope this email finds you well!

We're reaching out to share some exciting news. As we continue on our journey to deliver even more value, we've made the difficult decision to adjust our pricing — effective March 1, the Team plan will move from $49 to $59 per month.

Rest assured, this change will allow us to enhance our platform and provide you with a seamless experience. As a valued customer since 2022, you'll keep your current price until June 1.

If you have any questions, please don't hesitate to reach out. We're always here to help!

Best regards,
Dana from the customer team
```

After:
```
Subject: Your Team plan price changes on March 1

Hi Sarah,

On March 1 the Team plan goes from $49 to $59 a month. You've been with us since 2022, so your price stays at $49 until June 1.

If you have questions, reply to this email and I'll answer.

Dana
Customer team
```

Notes: the subject line says what the email is about, and the price change comes first instead of being called exciting news. The draft gave no real reason for the increase, only vague words about value. Ask the sender for the real reason; if there is none they can share, leave the sentence out instead of keeping the vague one.

## 6. Turkish LinkedIn post, a person

Facts: the first enterprise customer signed a few days ago; annual contract of 1.2 million TL; a sales process of seven months; 11 meetings; a 214-question security questionnaire; two people on the team spent nearly all their time on it; the founder thinks it was worth it and values what they learned more than the contract; their security documents are now ready; the goal is to halve the process for the next enterprise customer.

Önce (Before):
```
Kurumsal satış bir maraton, sprint değil. 🏃‍♂️

Geçtiğimiz günlerde ilk kurumsal müşterimizle sözleşme imzaladık ve bu yolculukta öğrendiğim dersleri sizlerle paylaşmak istiyorum. 🙏

Süreç tam 7 ay sürdü.

11 toplantı.

214 soruluk bir güvenlik anketi.

Ve ekibimizden 2 kişinin neredeyse tüm zamanı.

Peki buna değdi mi? Kesinlikle! Yıllık sözleşme bedeli 1,2 milyon TL. 💰

Ama asıl önemli olan para değil. Asıl önemli olan, bu süreçte kazandığımız tecrübe.

Artık güvenlik dokümanlarımız hazır. Bir sonraki kurumsal müşteride süreci yarıya indirmeyi hedefliyoruz.

Unutmayın: Sabır, kurumsal satışın anahtarıdır. 🔑

Siz kurumsal satışta neler yaşadınız? Yorumlarda buluşalım! 👇

#kurumsalsatış #B2B #girişimcilik #startup #satış
```

Sonra (After):
```
Birkaç gün önce ilk kurumsal müşterimizle yıllık 1,2 milyon TL'lik bir sözleşme imzaladık. Satış süreci 7 ay sürdü.

Bu 7 ayda 11 toplantı yaptık ve 214 soruluk bir güvenlik anketini doldurduk. Ekibimizden 2 kişi bu süre boyunca neredeyse yalnızca bu satışla uğraştı.

Bence buna değdi. Sözleşmeden de değerli olan, bu sürede öğrendiklerimiz: güvenlik dokümanlarımız artık hazır ve bir sonraki kurumsal müşteride süreci yarıya indirmeyi hedefliyoruz.

Kurumsal satış yapanlara bir sorum var: güvenlik anketi size sürecin hangi aşamasında geliyor?
```

Notes: 546 characters, linted with `--lang tr`. The founder's view that the learning mattered more than the money stays, said as an opinion ("Bence") instead of a contrast. Cut: the marathon saying, the sentence promising to share lessons, the lecture before the close, the call to comment, the hashtags. See `turkish.md` for the habits behind each cut.

## 7. A writer whose own posts use dashes and emoji

The writer's notes: onboarding cut from 7 screens to 3; activation went from 41% to 58% in 30 days; the point was less thinking for a new user. Three of their real posts, saved as `my_posts.txt`:

The writer's samples (their voice, not bad examples):
```
Shipped the new onboarding today — 3 screens instead of 7. Took us two sprints and one very long argument about the progress bar 😅
---
Hired our second designer this week. Portfolio was good, the take-home was better — she redesigned our pricing page and found two bugs on the way 🙌
---
Small thing we changed: invoices now show the due date in the email subject. Late payments dropped from 18% to 11% in a month 📉
```

Before (a generated draft from the notes):
```
Here's the thing — most onboarding flows are way too long. 🚀

We cut ours from 7 screens to 3. The result? Activation went from 41% to 58% in 30 days. 🎉

It's not about fewer screens. It's about less thinking.

Let that sink in. 💡
```

Command:
```bash
python3 scripts/copy_lint.py draft.txt --lang en --samples my_posts.txt
```

With the samples, `dash_connector` is allowed (the writer uses about one dash per post) and four blocking findings remain: two stock lines, the reveal question and the contrast.

After (checked with `--samples my_posts.txt`):
```
We cut onboarding from 7 screens to 3 — activation went from 41% to 58% in 30 days 🎉 Fewer screens meant less thinking for someone who just signed up.
```

Lint output on the rewrite with the samples:
```
0 blocking, 0 scored, slop score 0.0 per 100 words (23 words)
```

Notes: one dash and one emoji at the end of a line, the way the writer's own posts use them, and the short, plain sentences of their samples. Cut: the claim that most onboarding flows are too long, which was not in the notes. Without `--samples` the lint would block the dash, which is the point of passing the samples.
