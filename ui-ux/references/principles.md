# Principles — each with a test and an example

Run the test. "Feels intuitive" is not a check.

## 1. Obvious primary action
One per view; the most prominent thing after the content.
**Test:** Reveal the screen for two seconds. Name the primary action. Is anything competing?
**Example:** Checkout: one filled "Place order" button. "Back to cart" and "Promo code" are text links.

## 2. Fewest decisions
Every field, toggle, and option is a decision. Default it.
**Test:** Count decisions on the happy path. For each: what share of users change the default? Under ~20% → hide under Advanced or remove.
**Example:** "Export" exports CSV of the current view immediately. Format and columns live behind "Export options…".

## 3. Familiar over novel
A known pattern costs zero learning. A novel one costs learning every time.
**Test:** Is there a platform or in-app convention for this? If you're not using it, which step does the novel version remove?
**Example:** Mobile settings as a grouped list with chevrons, not a custom menu.

## 4. Recognition over recall
Never make the user remember where they are, what's selected, or what mode is on.
**Test:** Location visible? Selection visible? Any active mode not shown?
**Example:** Active filters as removable chips above the list, with "12 of 340".

## 5. Immediate feedback
Every action responds within ~100 ms. Silence means double-clicks and "is it broken?"
**Test:** For every control: what appears the instant it's used, on completion, on failure?
**Example:** Save → "Saving…" disabled → "Saved ✓" 2 s → normal. Failure: inline message, button re-enabled, input kept.

## 6. Reversible over confirmed
Confirmations get clicked through. Undo is safer and faster. Confirm only destructive *and* irreversible.
**Test:** For each "Are you sure?" — could it be Undo?
**Example:** Delete removes the item and shows "Deleted · Undo" for 6 s. Deleting an account requires typing its name.

## 7. Plain words
The user's vocabulary, not the code's. Buttons say what happens.
**Test:** Read each string to someone outside the product. Understood? Does each button say what clicking does?
**Example:** "Delete 3 photos" not "Confirm". "Couldn't send — check your connection" not "Error 503". "Customers" not "Accounts (Type B)".

## 8. Progressive disclosure
Show the common case; reveal the rest on demand.
**Test:** List everything on screen. Which items does every user need every visit? The rest collapse or move down a level.
**Example:** New-item form shows name and two required fields. "More options" expands tags, schedule, visibility.

## 9. Consistency
Same thing, same look, same place, same behavior, everywhere.
**Test:** Find this element's counterpart elsewhere in the app. Same term, placement, behavior? If not, match it — never introduce a third.
**Example:** Every list has "+ New" top-right. So does this one.

## 10. Errors are instructions
What happened, what to do, where it happened, input preserved.
**Test:** Does each error tell the user what to do? Is it next to the cause? Is input kept?
**Example:** Under the field: "Email needs an @ — e.g. name@company.com". Not a top banner saying "Validation failed".

## Tie-breaker
When two principles conflict: which choice lets a first-time user finish the primary task in fewer steps and fewer decisions? Daily-user speed comes second and can usually be added without hurting the first-timer (shortcuts, remembered defaults, "don't ask again").