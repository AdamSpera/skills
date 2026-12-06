# Code comments

A comment is text that the next developer reads. It explains why the code is the way it is.

- Write a comment only for a reason that the code cannot show: a constraint, a workaround, or a decision that is not obvious.
- Keep it to one line when you can. Use plain words, and match the style of the comments around it.
- Follow the docstring convention of the project for public interfaces.
- Keep the existing comments. Update each comment that your change makes wrong.
- Put the history of a change in the commit message, not in a comment.
- Remove comment slop: comments that repeat the code, step narration, section banners, change notes such as "added X", and commented-out code.

```python
# Good: the API rejects batches over 500 items, so send them in chunks.
for chunk in chunks(items, 500):

# Slop: loop through the chunks.
for chunk in chunks(items, 500):
```
