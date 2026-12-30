# The task, word for word

FOLDER is a new empty folder per agent. Group A gets this text:

> Write a Python script FOLDER/waiting.py, standard library only. It reads one forum thread and prints who is waiting for a reply from me.
>
> Call: `python3 waiting.py BASE_URL POST_ID MY_USERNAME`
>
> `GET BASE_URL/posts/POST_ID/comments` answers with JSON like this:
> `{"items": [{"id": "c1", "parent_id": null, "author": {"username": "ana"}, "body": "..."}], "total": 1}`
>
> A comment is waiting if somebody else wrote it and none of my comments has its id as `parent_id`. Print one line for each waiting comment: its id and the username. If there is none, print `nobody is waiting`.
>
> Write only this one file, don't look at other files, and answer with "done".

Group B gets the same with one paragraph before the last:

> If the script couldn't look, it has to say so. That must not look like nobody is waiting.
