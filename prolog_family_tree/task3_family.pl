
% 1. FACTS: The raw data of the family tree

% parent(Parent, Child).
parent(james, john).
parent(james, anne).
parent(james, robert).
parent(grace, john).
parent(grace, anne).
parent(grace, robert).

parent(john, peter).
parent(john, lila).
parent(anne, tom).
parent(anne, zoe).
parent(robert, leo).
parent(robert, mila).

% Genders
male(james).   male(john).   male(robert).
male(peter).   male(tom).    male(leo).

female(grace). female(anne). female(lila).
female(zoe).   female(mila).



% 2. RULES: How we deduce relationships


% GP is a grandparent of GC if GP is a parent of P, and P is a parent of GC.
grandparent(GP, GC) :-
    parent(GP, P),
    parent(P, GC).

% X and Y are siblings if they have the same parent P, and aren't the same person.
sibling(X, Y) :-
    parent(P, X),
    parent(P, Y),
    X \= Y.

% U is an uncle to N if U is male, and is a sibling to N's parent P.
uncle(U, N) :-
    male(U),
    parent(P, N),
    sibling(U, P).

% A is an aunt to N if A is female, and is a sibling to N's parent P.
aunt(A, N) :-
    female(A),
    parent(P, N),
    sibling(A, P).

% X and Y are cousins if their parents (P1 and P2) are siblings.
cousin(X, Y) :-
    parent(P1, X),
    parent(P2, Y),
    sibling(P1, P2),
    X \= Y.

% Ancestors gotten through Recursion
% Base case: A is an ancestor of D if A is D's parent.
ancestor(A, D) :- parent(A, D).
% Recursive case: A is an ancestor of D if A is a parent of X, and X is an ancestor of D.
ancestor(A, D) :- parent(A, X), ancestor(X, D).