# A file that passed the checksum and proved the wrong thing

The draft needed an earlier argument about constructing two zero surfaces. One delivery contained a result on finite response along a path. The bytes matched the manifest. The statement answered a different question.

At 12:38 UTC on 1 October the [coordinator’s note](https://github.com/ddd99-debug/single-far-field-root/blob/b4967d7ef36138eab49376563c45348ac0b0be41/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_093/phase087/ROOT_INPUT_SCOPE_NOTICE_001.md) flagged the mismatch. The request used the labels G001–G004. Request 4 of C080 covered E1–E3/F. A search found no separate package under the first labels. The researchers then asked for the earlier analytic construction itself.

The [second delivery](https://github.com/ddd99-debug/single-far-field-root/blob/b4967d7ef36138eab49376563c45348ac0b0be41/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_093/phase087/INPUT_DELIVERY_002.json) brought back 36 files from C035 at 13:08 UTC. The draft included the full 181,220 bytes of item D02. The project compared each of the 36 source blobs to the corresponding staged file. The discrepancy concerned the choice of input.

## Replay the decision

~~~sh
python -B -m replay case c093
~~~

Compare the output with the [saved transcript](../examples/c093.txt). The first line shows why C080 was excluded. The [case file](../examples/c093.json) stores both labels, the file sizes and digests, the reviewed versions and the event times. A reader supplied the comparison of the two statements. The program can detect an inconsistent decision once that comparison is recorded.

The [checker](../replay/core.py) also pairs each review with its manuscript and checks the order of twelve events. The record contains a later copy of the request list, made at 13:01 UTC. The earlier search at 12:40 therefore precedes the saved list.

## Try a failure

[The tests](../tests/test_replay.py) change one fact at a time. Each starts from the intact record.

| Change | Why the checker stops |
| --- | --- |
| Accept the file despite the different labels | The recorded scope still differs. |
| Attach an October draft review to the edited manuscript | The reviewed version has changed. |
| Move the request after its response | The event times are inconsistent. |
| Move line 1364 outside the patch | The cited passage is no longer in the change. |

~~~sh
python -B -m unittest discover -s tests -p test_replay.py -v
~~~

To try another change, edit a copy and pass `--input changed.json` to the replay command. The command also compares the complete file with its stored digest. The original files and private conversations stay outside this exercise.

[Inspect the patch](revision.md) · [Run the numerical programs](../verification/README.md)
