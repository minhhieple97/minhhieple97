<p align="center">
  <a href="https://klar-ai.com/who/">
    <picture>
      <source media="(prefers-color-scheme: dark) and (max-width: 600px)" srcset="./assets/hero-dark-mobile.svg" />
      <source media="(max-width: 600px)" srcset="./assets/hero-light-mobile.svg" />
      <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
      <img alt="Minh Hiep Le, Full Stack Software Engineer on klarva by KLAR.ai. The one who helps make it all work. Four switches turn on: web app, AI services, backend, infrastructure. A brief is ready." src="./assets/hero-light.svg" width="100%" />
    </picture>
  </a>
</p>

<p align="center">
  <a href="https://klarva.ai"><strong>klarva.ai</strong></a> &nbsp;·&nbsp;
  <a href="https://klar-ai.com/who/">The team</a> &nbsp;·&nbsp;
  <a href="https://www.linkedin.com/in/minhhieple97">LinkedIn</a> &nbsp;·&nbsp;
  <a href="mailto:leminhhiep97@outlook.com.vn">Email</a> &nbsp;·&nbsp;
  +84&nbsp;889&nbsp;644&nbsp;797 &nbsp;·&nbsp;
  <a href="./RESUME.md">CV</a>
</p>

Hi, I'm Hiep, a full stack software engineer in Vietnam. The line above is how [KLAR.ai introduces me](https://klar-ai.com/who/), and it's a fair job description.

I work on **[klarva](https://klarva.ai)**, an AI social media strategist for in-house teams. It researches TikTok, checks ideas against your brand and writes a brief your team can go and film. It won't make the video for you, and that's on purpose. In KLAR.ai's words:

> Less replacing humans. More helping humans do what they're good at.

## How a brief gets made

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark) and (max-width: 600px)" srcset="./assets/brief-dark-mobile.svg" />
    <source media="(max-width: 600px)" srcset="./assets/brief-light-mobile.svg" />
    <source media="(prefers-color-scheme: dark)" srcset="./assets/brief-dark.svg" />
    <img alt="Diagram. What a social team sees: your brand, look around, get briefs, your call. What Hiep works on underneath: sign-up and API, research jobs, AI services and the web app, with discarded briefs feeding back into the AI services. Terraform, CI/CD, tests, monitoring and Stripe billing sit under everything." src="./assets/brief-light.svg" width="100%" />
  </picture>
</p>

## My part of klarva

We're a small team, so my work runs from the screen to the servers.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark) and (max-width: 600px)" srcset="./assets/part-dark-mobile.svg" />
    <source media="(max-width: 600px)" srcset="./assets/part-light-mobile.svg" />
    <source media="(prefers-color-scheme: dark)" srcset="./assets/part-dark.svg" />
    <img alt="Four animated scenes of Hiep's work on klarva. Web app: a brief is dragged onto the week. AI services: a discarded brief teaches the next one. Backend: a failed job comes back and finishes. Infrastructure: workers grow with the load, then go back to zero." src="./assets/part-light.svg" width="100%" />
  </picture>
</p>

| Where | What I do |
| :--- | :--- |
| **Web&nbsp;app** | The React and TypeScript app where teams read their briefs, drag them onto a content calendar and rework them in Workshop. |
| **AI&nbsp;services** | Brand analysis and brief writing across several LLM providers. When a team discards a brief, the reason is stored and searched the next time klarva writes for them. Prompt and model changes are tested for quality, cost and valid output. |
| **Backend** | Python on Lambda and ECS Fargate, tied together with Step Functions and SQS. A job that runs twice does no harm, and a job that fails waits in a queue to be recovered. Stripe handles subscriptions. |
| **Infrastructure** | AWS, written in Terraform and shipped through GitHub Actions. Workers scale to zero when there's nothing to do. pytest, Jest and Playwright cover the code. |

## The skills behind it

What I use on klarva, next to the other places I've used it.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark) and (max-width: 600px)" srcset="./assets/skills-dark-mobile.svg" />
    <source media="(max-width: 600px)" srcset="./assets/skills-light-mobile.svg" />
    <source media="(prefers-color-scheme: dark)" srcset="./assets/skills-dark.svg" />
    <img alt="Skills by place. On klarva: React, TypeScript, Python, REST APIs, LLMs, RAG, evals, Lambda, ECS Fargate, SQS, EventBridge, DynamoDB, S3, Terraform, Stripe, pytest and Playwright. Elsewhere: NestJS, RabbitMQ, Redis, AWS CDK, Kinesis, CloudFront, MongoDB, Next.js, BullMQ, PostgreSQL, Docker and Cloudflare Workers." src="./assets/skills-light.svg" width="100%" />
  </picture>
</p>

I'm also an AWS Certified Solutions Architect (Associate).

## Other things I've built at work

- **The Digital Group, 2023 to now.** Payroll sync for 80,000+ employees, at about 200,000 events a day. I also led a team of three on an HR asset module for a company with 10,000+ employees.
- **Audience Serv, 2021 to 2023.** Moved a tracking platform from EC2 to serverless AWS. It handles 1,000+ events a second, and AWS costs went down 40%.
- **Finhay, 2019 to 2021.** Real-time support chat for up to 10,000 requests a day, and the engine that renews savings deposits.

The long version is in [my CV](./RESUME.md).

## And on my own time

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark) and (max-width: 600px)" srcset="./assets/own-dark-mobile.svg" />
    <source media="(max-width: 600px)" srcset="./assets/own-light-mobile.svg" />
    <source media="(prefers-color-scheme: dark)" srcset="./assets/own-dark.svg" />
    <img alt="Three side projects. flash-sale-system: 100 units, none oversold. office-combat: three replies to overtime. PocketPlate.ai: a paper menu becomes a storefront." src="./assets/own-light.svg" width="100%" />
  </picture>
</p>

- **[flash-sale-system](https://github.com/minhhieple97/flash-sale-system)** sells one limited product to a crowd without overselling it. In a stress test, 5,000 requests went for 100 units: 100 got one, 4,900 were turned away and the server never errored. Another test takes the database down for 45 seconds. NestJS, Redis, BullMQ, PostgreSQL and React.
- **[office-combat](https://github.com/minhhieple97/office-combat)** is *Công Sở Thực Chiến*, a card game about office politics in Vietnamese and English. Your manager messages at 10:30 PM on a Friday about a "five-minute" fix, and you have three reply cards and three rounds to keep your weekend. Next.js on Cloudflare Workers.
- **[PocketPlate.ai](https://pocketplate.ai)** gives restaurants a website and online ordering. It reads the printed menu for them, so nobody types it in by hand, and takes payments through Stripe.
