---
name: to-spec
description: "Собирает согласованные требования в спецификацию и сохраняет её в GitLab."
disable-model-invocation: true
---

Собери спецификацию из текущего разговора и кода. Опирайся на уже согласованные решения, глоссарий и ADR проекта.

## Порядок работы

1. Определи GitLab-проект по инструкции проекта или по `origin`. Для карточки КОРЫ открой проектную инструкцию по связи с GitLab. Найди или создай родительский Issue по её правилам. Читай КОРУ. Любую запись в КОРУ выполняй только по прямому поручению пользователя на это действие в КОРЕ.
2. Выбери точки проверки на уровне штатных команд или внешнего интерфейса. Переиспользуй согласованные сценарии проверки. Отметь открытые вопросы в спецификации.
3. Напиши спецификацию по шаблону ниже. Используй термины проекта. Отметь проверенное поведение и проверки, которые предстоит выполнить.
4. Опубликуй спецификацию в GitLab по правилам проекта. Для карточки КОРЫ сохраняй её в Wiki проекта родительского Issue и добавь в Issue ссылку. Для других задач используй место, указанное в инструкции проекта, или его GitLab Wiki. Сверь доступ к материалам и открой опубликованную страницу. Если проект не определён или место хранения недоступно, сохрани спецификацию локально и укажи причину.
5. Верни ссылку на спецификацию. Ставь `ready-for-agent` на рабочую задачу по правилам triage проекта, если они предусматривают эту метку.

<spec-template>

## Problem Statement

The problem that the user is facing, from the user's perspective.

## Solution

The solution to the problem, from the user's perspective.

## User Stories

A LONG, numbered list of user stories. Each user story should be in the format of:

1. As an <actor>, I want a <feature>, so that <benefit>

<user-story-example>
1. As a mobile bank customer, I want to see balance on my accounts, so that I can make better informed decisions about my spending
</user-story-example>

This list of user stories should be extremely extensive and cover all aspects of the feature.

## Implementation Decisions

A list of implementation decisions that were made. This can include:

- The modules that will be built/modified
- The interfaces of those modules that will be modified
- Technical clarifications from the developer
- Architectural decisions
- Schema changes
- API contracts
- Specific interactions

Do NOT include specific file paths or code snippets. They may end up being outdated very quickly.

Exception: if a prototype produced a snippet that encodes a decision more precisely than prose can (state machine, reducer, schema, type shape), inline it within the relevant decision and note briefly that it came from a prototype. Trim to the decision-rich parts, not a working demo, just the important bits.

## Testing Decisions

A list of testing decisions that were made. Include:

- A description of what makes a good test (only test external behavior, not implementation details)
- Which modules will be tested
- Prior art for the tests (i.e. similar types of tests in the codebase)

## Out of Scope

A description of the things that are out of scope for this spec.

## Further Notes

Any further notes about the feature.

</spec-template>
