---
name: trello
description: Read and manage Alex's Trello boards, lists, and cards. Use when asked about Trello tasks, cards, boards, or to create/move/update cards.
---

# Trello Skill

## Credentials
- Stored at: `~/.openclaw/credentials/trello.json`
- Load key and token from that file at runtime — never hardcode in skill files

## Alex's Boards
| Board | ID |
|---|---|
| Cyber MBA | 685c08788ef30ec0d7354efb |
| Finterpret - New | 661d9394aeaf631696945156 |
| Nervous Marlin | 66e359e7e20cfa93814bffb6 |
| Personal ToDos | 66e464e8045c2c59af1be0fe |
| Projects - General | 65f6b730caadfe2447051db8 |
| TeamDesk | 685c08788ef30ec0d7354efb |
| Web agency | 67224a114bcbe14c1283c1bd |
| Winclients.ai | 6828e6b2c7c988bbeb1816f2 |

## Common API Calls

### Get lists on a board
```bash
curl -s "https://api.trello.com/1/boards/{boardId}/lists?key=KEY&token=TOKEN"
```

### Get cards on a board
```bash
curl -s "https://api.trello.com/1/boards/{boardId}/cards?key=KEY&token=TOKEN"
```

### Get cards in a list
```bash
curl -s "https://api.trello.com/1/lists/{listId}/cards?key=KEY&token=TOKEN"
```

### Create a card
```bash
curl -s -X POST "https://api.trello.com/1/cards" \
  -d "idList={listId}&name={name}&desc={desc}&key=KEY&token=TOKEN"
```

### Move a card to a list
```bash
curl -s -X PUT "https://api.trello.com/1/cards/{cardId}/idList" \
  -d "value={listId}&key=KEY&token=TOKEN"
```

### Archive a card
```bash
curl -s -X PUT "https://api.trello.com/1/cards/{cardId}/closed" \
  -d "value=true&key=KEY&token=TOKEN"
```

### Add a comment to a card
```bash
curl -s -X POST "https://api.trello.com/1/cards/{cardId}/actions/comments" \
  -d "text={comment}&key=KEY&token=TOKEN"
```

## 🚨 Action Rules (Non-Negotiable)
- **ONLY take action** (create, update, move, archive, comment) on cards in **Personal ToDos** (ID: `66e464e8045c2c59af1be0fe`)
- **ONLY act on cards labeled/tagged "Clovis"** — never touch cards without that label
- **Reading/retrieving** info from any board is fine
- If asked to action something outside Personal ToDos or without the Clovis tag → **refuse and explain why**

## Workflow
1. Read credentials from `~/.openclaw/credentials/trello.json`
2. Use `curl` to call the Trello API
3. Parse JSON results with `python3`
4. If board/list not clear from context, fetch lists first to find the right one
5. Before any write action: verify the card is in Personal ToDos AND has the Clovis label
