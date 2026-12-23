# Development notes

## 23 December 2026

### Standalone Python sample

Three deterministic examples and 13 unit tests cover coordinated movement, cancellation and the limits of observation. The examples use synthetic numbers and events. The tests can be reproduced locally with the commands in the README.

### Research prototype

The working game links a language model to an Unreal Engine environment. The model first expresses an intention in its own words. A separate step translates it into a proposed action. The system checks the actor, circumstances and available evidence before issuing a command. A later observation can reflect what the engine measured.

A controlled interruption showed why the distinction matters. A movement had already begun when a stop was requested. The route stayed stopped until a fresh request arrived. Likewise, initiating a reach did not by itself lift Black in the controlled contact tests.

The engineering build is under review. The controlled conditions do not establish that a character would initiate the same interaction spontaneously. How players interpret the behaviour remains an open research question.

This page records a dated summary. The public example and the research build have separate test sets.
