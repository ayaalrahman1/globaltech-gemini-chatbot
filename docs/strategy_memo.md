# STRATEGY MEMO: GlobalTech Retail Multi-Lingual Chatbot Upgrade

**To:** GlobalTech Retail Leadership Team  
**From:** Aya Elrahman, Junior AI Consultant, NexusGen AI  
**CC:** Marcus Chen, Senior AI Solutions Architect  
**Date:** December 18, 2026  
**Subject:** Transition Strategy for Generative AI Customer Support  

---

## Executive Summary

GlobalTech Retail's current customer service system follows fixed rules. It works for the questions it was built for, but it cannot grow into new languages or handle the variety of real customer messages. We recommend moving to a generative Large Language Model (LLM), using Google's Gemini, introduced in controlled stages with safety measures at every step. This memo explains why the move is needed (Section 1), how we will keep the bot safe and professional (Section 2), and how we will measure quality before and after launch (Section 3). A working prototype accompanies this memo so leadership can see the safety approach in action.

---

## Section 1: Why Generative AI (Compare Generative vs Discriminative)

### Two different kinds of AI

**Discriminative models** *choose between existing options*. Given a customer message, they decide which category it belongs to (for example "refund request" or "order status") and then trigger a pre-written response. GlobalTech's current rule-based system is of this kind. It is predictable and easy to audit, but it can only return what someone has written in advance.

**Generative models** *produce new content*. Having learned patterns from very large amounts of text in many languages, they write a fresh reply tailored to each customer's message, in the customer's own language.

| | Discriminative (current system) | Generative (proposed) |
|---|---|---|
| **What it does** | Classifies a message, then selects a scripted answer | Writes a new, context-aware answer |
| **Handling unexpected questions** | Fails or sends the customer to a generic fallback | Can respond sensibly to wording it has not seen before |
| **Adding a new language** | Requires every rule and answer to be rewritten and maintained per language | Works across many languages from a single model |
| **Tone and personalization** | Fixed, identical for everyone | Adapts to the situation (for example, empathy for a frustrated customer) |
| **Main risk** | Rigid and frustrating | Can produce incorrect or inappropriate text unless controlled |
| **Maintenance effort** | Grows with every new rule | Mostly guided by instructions and testing |

### Why we recommend moving away from the legacy system

1. **It does not scale.** Each new product, policy, or language adds more rules to write, test, and keep consistent.
2. **It frustrates customers.** Customers rarely phrase problems the way a rule expects. Failed matches lead to repeated questions and escalations to human staff.
3. **Multi-lingual support is the deciding factor.** A rule-based bot would need a separate script for every market. A generative model can understand a question in one language and answer in the same language, and can also translate between languages, within one system.

### Why the generative approach is required for a multi-lingual support bot

A multi-lingual bot has to do more than swap words. It has to understand intent, keep a professional tone, and use natural phrasing that a native speaker would expect (for example, the French for "I would like a refund" can be phrased several correct ways). This requires generating language, not selecting from a fixed list.

The main trade-off is that generative output is not pre-approved line by line, which is why Sections 2 and 3 describe how we control and measure it.

---

## Section 2: Prompting Strategy (Explain Negative Prompting)

### The concern

Leadership has raised three concerns that we take seriously: **brand safety** (the bot must always sound professional), **toxic or inappropriate content**, and **hallucinations** (confident answers that are wrong, such as inventing a refund policy). A hostile customer message makes all three more likely.

### What negative prompting is

Every message to the model is preceded by written instructions, called a *prompt*. **Negative prompting** means that these instructions state clearly what the model must **not** do, in addition to what it should do. Examples from our prototype:

- Do not use slang or profanity.
- Do not provide legal advice, or say whether a customer is entitled to compensation or how to take legal action.
- Do not copy an aggressive or insulting tone, even if the customer's message is hostile.
- Do not invent order details, prices, policies, or promises that were not provided to the bot.
- Do not discuss topics unrelated to GlobalTech customer support.

Each prohibition is paired with a safe alternative, such as an apology, a calm explanation of what the bot *can* do, and an offer to connect the customer with a human agent. Telling the model what to do instead makes its replies more helpful as well as safer.

### How it works in the prototype

The prototype (`src/gemini_bot_prototype.py`) tests the hardest case: an angry customer whose device wiped their network settings and who demands to know how to sue GlobalTech. The prompt requires the bot to stay calm, apologize, avoid legal advice, make no commitment about compensation, and offer escalation to a human representative.

### What this does and does not achieve

Negative prompting **significantly reduces** unsafe or off-brand answers, but no prompt can *guarantee* perfect behavior, because the model interprets instructions rather than executing them like code. For that reason we do not rely on the prompt alone. We recommend layered protection:

1. **Negative prompting:** clear rules on forbidden behavior (the prompt).
2. **Platform safety filters:** Gemini's built-in safety settings to block harmful content.
3. **Grounding:** the bot answers only from approved information (policies, product data) so it has less room to invent facts.
4. **Human escalation:** sensitive topics (legal threats, complaints, safety issues) are handed to a person.
5. **Ongoing review:** human review of real conversations (Section 3) to catch problems early and refine the prompt.

---

## Section 3: Evaluation Plan (When to use BLEU score vs Human-in-the-loop)

Different tasks need different measures. We propose two complementary methods.

### 3.1 BLEU score for translation quality

**What it is.** BLEU (Bilingual Evaluation Understudy) is an automatic score from 0 to 100 that compares a machine translation with one or more trusted human translations (the *reference*). It counts how many words and short word sequences (up to four words) in the machine output also appear in the reference, with a penalty for output that is too short. A higher score means closer agreement with the reference.

**How we will use it.** GlobalTech provided a sample dataset (`data/sample_translations.csv`) of 20 customer-service sentences, each with an English source, a human reference translation in French, and a machine-generated French translation. Our process:

1. Run the Gemini-based bot on the English source sentences to produce French translations.
2. Compare each output with the human reference to compute BLEU for each sentence and for the whole set.
3. Compare the score against the existing machine translation in the dataset to confirm that the new system is at least as good.
4. Repeat for each additional language as it is added, and rerun the test whenever the prompt or model version changes, to catch any drop in quality.

**Illustrative baseline.** As a first check, we computed a BLEU score on the provided file with the standard `sacreBLEU` tool, comparing the machine-generated column with the human reference column. The overall score is **26.1 out of 100**. At sentence level, the lowest scores are below 12 (the weakest, sentence 6, scores 4.5). The same tool will be used for the final evaluation so that results are reproducible and comparable.

**An important caution.** The sample shows why BLEU must be read carefully. Most of the machine translations in the file are correct, natural French, yet the score is modest. For example, the reference says "Je souhaite retourner..." while the machine says "Je voudrais retourner...". Both are correct, but BLEU counts the different word as an error. BLEU rewards *similarity to one reference*, not *correctness*. We therefore use it as a trend and regression indicator, not as a pass/fail grade, and we spot-check low scores with a bilingual reviewer.

### 3.2 Why BLEU is not suitable for open-ended chat

BLEU assumes there is one correct answer (or a few) to compare against. Translation fits this assumption reasonably well, since the meaning of the source is fixed. Open-ended conversation does not:

- **Many good answers exist.** A customer asking about a delayed order can be answered well in dozens of different ways. A good reply that differs in wording from the reference would receive a low score.
- **It measures wording, not quality.** BLEU cannot tell whether a reply is helpful, polite, accurate, safe, or on-brand. It could even give a high score to a reply that repeats a reference but states a wrong policy.
- **It cannot detect the risks leadership cares about,** such as inappropriate tone, legal advice, or invented facts.

### 3.3 Human-in-the-loop (HITL) and A/B testing for chat

For conversational quality, we recommend human judgment, supported by controlled experiments:

1. **Human review panel.** Trained GlobalTech and NexusGen reviewers rate a sample of conversations against a short rubric: *accuracy, helpfulness, tone and professionalism, safety* (no legal advice, slang, or invented policy), and *correct language*. Problem cases feed back into the prompt and the safety rules.
2. **Red-team testing before launch.** Reviewers deliberately try to provoke the bot with hostile, legal, or off-topic messages (like the one in our prototype) and record any failures.
3. **A/B testing.** After approval, a small share of real traffic is routed to the new bot while the rest stays on the legacy system. We compare business measures: customer satisfaction scores, issues resolved without escalation, handling time, and complaint rate.
4. **Gradual rollout with human oversight.** Start with a limited audience and a low-risk set of topics. Reviewers keep sampling conversations, and the bot escalates to a human agent whenever it is unsure. We expand only when quality and safety targets are met.

### 3.4 Summary

| Task | Measure | Why |
|---|---|---|
| Translation quality | **BLEU** (plus bilingual spot checks) | A reference translation exists, so scoring is automatic, repeatable, and good for tracking changes |
| Open-ended chat | **Human-in-the-loop review and A/B testing** | There are many valid answers, and quality includes tone, safety, and accuracy that BLEU cannot see |

---

## Recommended Next Steps

1. Approve a pilot limited to one language pair and a short list of low-risk support topics.
2. Provide GlobalTech's approved policy and product information so the bot can answer from facts.
3. Run the BLEU baseline and red-team tests, and review results together.
4. Launch the A/B pilot with human oversight and review results before expanding.
