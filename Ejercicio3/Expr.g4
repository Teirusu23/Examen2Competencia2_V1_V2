grammar Expr;

root: expr EOF ;    

expr: NUM | CADENA ;

TRUE: 'true';
FALSE: 'false';
NULL: 'null';
LLAVEA: '{';
LLAVEC: '}';
CorchA: '[';
CorchC: ']';
DosPun: ':';
Coma: ',';
CADENA : '"' ( '\\' . | ~["\\] )* '"' ;
NUM: [+-]?[0-9]+('.'[0-9]+)?('e'[+-]?[0-9]+)? ;

WS: [ \t\r\n]+ -> skip ;