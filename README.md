# Schedulers

Set of toy schedulers from Operating system theory.
These schedulers ideas are taken mainly from the Book "Operating Systems 
in three simple pieces".

The scope of this is purely to learn with an hands on approach, rather than only
reading the theory. I am sure that I left some bugs behind, and if that is the case,
feedback is welcome.

## MLQ Scheduler

The Multi Level Queue (MLQ) scheduler is a scheduler that is based over the principle of
having multiple queues, each one of which has a different priority. As in the book, the rules are
the following:

1. If `Priority(A) > Priority(B)` then A runs, B does not
2. If `Priority(A) = Priority(B)` then A and B run in Round Robin
3. When a job enters the scheduler, is positioned at the highest priority
4. Once a job uses more than time allocated `T` in an arbitrary number of burst, is demoted to lower priority queue
5. After a period `S`, all the jobs are moved to the highest priority queue

This scheduler is non deterministic, and is one of the most used (the principle at least).

## Deterministic Scheduler

TODO
