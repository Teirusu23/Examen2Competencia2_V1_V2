grammar Expr;

root: expr EOF ;    

expr: NUM | IDENTIFICADOR ;


PUBLIC: 'public';
PRIVATE: 'private';
CLASS: 'class';
STATIC: 'static';
VOID: 'void';
STRING: 'String';
INT: 'int';
DOUBLE: 'double';
INTEGER: 'integer';
FLOAT: 'float';
IF: 'if';
WHILE: 'while';
FOR: 'for';
CHAR: 'char';

LlaveA: '{';
ParentA: '(';
CorchA: '[';
CorchC: ']';
ParentC: ')';
PuntoComa: ';' ;

Igual: '=';
CompIg: '>=';
LlaveC: '}';
Punto: '.';
Suma: '+';
Resta: '-';
Multiplicacion: '*';
Division: '/';
Aumento: '++';
Decremento: '--';
Comp: '>';
Comp2: '<';
CompIg2: '<=';
AND: '&&';
OR: '||';
DOBI: '==';

CadenaChar:  '\'' ~["\r\n]* '\''; 
CADENA : '"' ~["\r\n]* '"' ;
NUM: [+-]?[0-9]+('.'[0-9]+) ;
IDENTIFICADOR: [_a-zA-Z][a-zA-Z0-9_]* ;

WS: [ \t\r\n]+ -> skip ;