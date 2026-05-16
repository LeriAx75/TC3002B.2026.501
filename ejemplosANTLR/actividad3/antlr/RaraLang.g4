grammar RaraLang;

// RaraLang - Iteracion 4: literales, strings, variables y operadores enteros.

prog : stmt* EOF ;

stmt
    : PRINT expr        #printStmt
    | ID ASSIGN expr    #assignStmt
    ;

expr
    : op=(NEGATE | MINUS) expr  #neg
    | LPAREN expr RPAREN        #paren
    | expr op=(TIMES | DIVIDE) expr
                            #mulDiv
    | expr op=(PLUS | MINUS | MODULO | DOUBLE_PLUS | AVERAGE) expr
                            #addSub
    | INT                   #int
    | BASED_NUMBER          #based
    | STRING                #string
    | ID                    #var
    ;

// Keywords

PRINT : 'print' ;
ASSIGN : '<--' ;
PLUS   : '+' ;
MINUS  : '-' ;
TIMES  : '×' ;
DIVIDE : '÷' ;
MODULO : '⊞' ;
DOUBLE_PLUS : '⊠' ;
AVERAGE : '≈' ;
NEGATE : '±' ;
LPAREN : '(' ;
RPAREN : ')' ;

// Literales e identificadores

INT          : [0-9]+ ;
BASED_NUMBER : '[' [0-9a-fA-F]+ ':' [0-9]+ ']' ;
STRING       : '"' (~["\r\n])* '"' ;
ID           : [a-zA-Z] [a-zA-Z0-9_]* ;

// Infraestructura

NEWLINE : [\r\n]+ -> skip ;
COMMENT : '#' ~[\r\n]* -> skip ;
WS      : [ \t]+  -> skip ;
