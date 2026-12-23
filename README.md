# SiuSik Agent

A small Python demonstration of embodied interaction in *In her company*.

Imagine looking up from the height of a cat. SiuSik reaches towards you. If you stay still, did you want her to pick you up? If you hold a key, have you decided what she will do?

The player controls Black, a nonverbal cat. SiuSik can act independently and has more power to change their surroundings. This example explores how to keep the two characters' actions distinct and leave the meaning of a gesture open to interpretation.

## Run the examples

Use Python 3.9 or newer. From the directory containing this README, run the following commands.

```sh
python3 -B demo.py
python3 -B -m unittest -v
```

The examples run offline with the Python standard library. The code is a standalone reconstruction of selected rules using synthetic inputs. It contains no Unreal project, live model, player records or research transcripts.

## Three questions you can test

### 1. Who starts and ends a lift?

In the example, SiuSik initiates a reach. For Black to be lifted, the player must keep F held and the simulation must report support. The player can withdraw. So can SiuSik.

| Input in the scripted sequence | Result |
| --- | --- |
| Black holds F without a reach | Idle |
| SiuSik reaches, support is present, F is released | Reaching |
| F is held and there is support | Carrying |
| Black releases F | Lowering begins in that frame |
| The ground is confirmed | Idle |

Try changing the fourth frame in [demo.py](demo.py) to `Frame(support=True)`. The carrying phase will never begin. The program consumes frame observations. A physics engine would supply the support and ground checks.

### 2. Can a stopped movement restart itself?

A route has an increasing request ID. Cancelling a route retires its request. A delayed repeat cannot restart it. A later request can begin another approach. See the two tests in `RouteTests` for the reverse case, where an old cancellation arrives after a new action.

### 3. What does the agent actually know?

The water example compares wave amplitude and water level separately. A smaller wave can coexist with an unchanged level. If Black remains still, the record can say that Black stayed still. The cause remains unknown. With no new measurement the outcome stays unresolved.

## Where to look

- [agency.py](agency.py) contains the state transitions and observation rules.
- [demo.py](demo.py) runs three short, deterministic examples.
- [test_agency.py](test_agency.py) covers release, interruption, stale requests, missing evidence and other boundary cases.
- [PROGRESS.md](PROGRESS.md) separates the scope of this sample from the development build.

These examples demonstrate the behaviour of rules under chosen inputs. They cannot establish how often a model initiates an action or how a human player experiences an encounter.
