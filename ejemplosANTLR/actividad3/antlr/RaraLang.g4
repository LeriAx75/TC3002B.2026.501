grammar RaraLang;

// RaraLang - Iteracion 2: literales, strings, print, variables y asignacion.

prog : stmt* EOF ;

stmt
    : PRINT expr        #printStmt
    | ID ASSIGN expr    #assignStmt
    ;

expr
    : INT           #int
    | BASED_NUMBER  #based
    | STRING        #string
    | ID            #var
    ;

// Keywords

PRINT : 'print' ;
ASSIGN : '<--' ;

// Literales e identificadores

INT          : [0-9]+ ;
BASED_NUMBER : '[' [0-9a-fA-F]+ ':' [0-9]+ ']' ;
STRING       : '"' (~["\r\n])* '"' ;
ID           : [a-zA-Z] [a-zA-Z0-9_]* ;

// Infraestructura

NEWLINE : [\r\n]+ -> skip ;
COMMENT : '#' ~[\r\n]* -> skip ;
WS      : [ \t]+  -> skip ;
