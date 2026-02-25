$ Official math library for Interprand
$ This is the first official library written for Interprand;

$ TODO: Implement the following:
$   Multiplication - DONE
$   Integer Division
$   GCD
$   Absolute Value 



$ Multiply function, expects stack to contain multiplier, multiplicand, top to bottom
LABEL MATH.MULTIPLY
    DEC PRODUCT
    PUSH 0
    POP PRODUCT
    DEC MULTIPLY.MULTIPLIER
    POP MULTIPLY.MULTIPLIER
    DEC MULTIPLY.MULTIPLICAND
    POP MULTIPLY.MULTIPLICAND
    LABEL ~MULTIPLY.MULT-LOOP
        LOAD MULTIPLY.MULTIPLIER
        JE0 ~MULTIPLY.POST
        PUSH 1
        SUB
        POP MULTIPLY.MULTIPLIER
        LOAD MULTIPLY.PRODUCT
        LOAD MULTIPLY.MULTIPLICAND
        ADD
        POP MULTIPLY.PRODUCT
        JMP ~MULTIPLY.MULT-LOOP
    LABEL ~MULTIPLY.POST
        LOAD MULTIPLY.PRODUCT

$       Clean up variables
        RMV MULTIPLY.PRODUCT
        RMV MULTIPLY.MULTIPLIER
        RMV MULTIPLY.MULTIPLICAND
        RETURN

$ Integer Division function, expects stack to contain divisor, multiplicand, top to bottom
LABEL MATH.INTDIV
    RETURN

$ GCD function, expects stack to contain B, A top to bottom
LABEL MATH.GCD
    RETURN

$ Absolute Value function, expects stack to contain an integer value
LABEL MATH.ABS
    DEC ABS.A
    POP ABS.A
    LOAD ABS.A

    DEC ABS.N
    POP ABS.N
    LOAD ABS.N

    DEC ABS.NP
    POP ABS.NP

    LABEL ~ABS.IS-NEGATIVE
        LOAD ABS.N
        JE0 ~ABS.NEGATIVE-TRUE
        PUSH 1
        ADD
        POP ABS.N

        LOAD ABS.NP
        JE0 ~ABS.NEGATIVE-FALSE
        PUSH 1
        SUB
        POP ABS.NP

    LABEL ~ABS.NEGATIVE-TRUE
        PUSH 1
        RETURN

    LABEL ~ABS.NEGATIVE-FALSE
        PUSH 0
        RETURN