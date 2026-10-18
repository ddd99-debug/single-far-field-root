The first actual preflight invocation exited with code 1 before any branch or old-round mutation. Path.read_text used the Windows default gbk encoding for the UTF-8 Goal observation and raised:

UnicodeDecodeError: 'gbk' codec can't decode byte 0xa1 in position 197: illegal multibyte sequence

The correction explicitly selects UTF-8 for the two JSON read_text calls. No clock, Goal, input bytes or baseline were replaced. The original tool return remains in this chat's public execution history; this note is a post-call account, not a relabeled original return.
