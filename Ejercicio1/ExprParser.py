# Generated from Expr.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,52,10,2,0,7,0,2,1,7,1,1,0,1,0,1,0,1,1,1,1,1,1,0,0,2,0,2,0,1,
        1,0,50,51,7,0,4,1,0,0,0,2,7,1,0,0,0,4,5,3,2,1,0,5,6,5,0,0,1,6,1,
        1,0,0,0,7,8,7,0,0,0,8,3,1,0,0,0,0
    ]

class ExprParser ( Parser ):

    grammarFileName = "Expr.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'public'", "'private'", "'class'", "'static'", 
                     "'void'", "'String'", "'int'", "'double'", "'integer'", 
                     "'float'", "'if'", "'while'", "'for'", "'char'", "'else'", 
                     "'foreach'", "'null'", "'not'", "'true'", "'false'", 
                     "'{'", "'('", "'['", "']'", "')'", "';'", "','", "'='", 
                     "'>='", "'}'", "'.'", "'+'", "'-'", "'*'", "'/'", "'++'", 
                     "'--'", "'>'", "'<'", "'<='", "'&&'", "'||'", "'=='", 
                     "':'", "'!'", "'~'", "'!='" ]

    symbolicNames = [ "<INVALID>", "PUBLIC", "PRIVATE", "CLASS", "STATIC", 
                      "VOID", "STRING", "INT", "DOUBLE", "INTEGER", "FLOAT", 
                      "IF", "WHILE", "FOR", "CHAR", "ELSE", "FOREACH", "NULL", 
                      "NOT", "TRUE", "FALSE", "LlaveA", "ParentA", "CorchA", 
                      "CorchC", "ParentC", "PuntoComa", "Coma", "Igual", 
                      "CompIg", "LlaveC", "Punto", "Suma", "Resta", "Multiplicacion", 
                      "Division", "Aumento", "Decremento", "Comp", "Comp2", 
                      "CompIg2", "AND", "OR", "DOBI", "DosPunt", "Neg", 
                      "CaracterNeg", "Exclamnega", "CadenaChar", "CADENA", 
                      "NUM", "IDENTIFICADOR", "WS" ]

    RULE_root = 0
    RULE_expr = 1

    ruleNames =  [ "root", "expr" ]

    EOF = Token.EOF
    PUBLIC=1
    PRIVATE=2
    CLASS=3
    STATIC=4
    VOID=5
    STRING=6
    INT=7
    DOUBLE=8
    INTEGER=9
    FLOAT=10
    IF=11
    WHILE=12
    FOR=13
    CHAR=14
    ELSE=15
    FOREACH=16
    NULL=17
    NOT=18
    TRUE=19
    FALSE=20
    LlaveA=21
    ParentA=22
    CorchA=23
    CorchC=24
    ParentC=25
    PuntoComa=26
    Coma=27
    Igual=28
    CompIg=29
    LlaveC=30
    Punto=31
    Suma=32
    Resta=33
    Multiplicacion=34
    Division=35
    Aumento=36
    Decremento=37
    Comp=38
    Comp2=39
    CompIg2=40
    AND=41
    OR=42
    DOBI=43
    DosPunt=44
    Neg=45
    CaracterNeg=46
    Exclamnega=47
    CadenaChar=48
    CADENA=49
    NUM=50
    IDENTIFICADOR=51
    WS=52

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class RootContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self):
            return self.getTypedRuleContext(ExprParser.ExprContext,0)


        def EOF(self):
            return self.getToken(ExprParser.EOF, 0)

        def getRuleIndex(self):
            return ExprParser.RULE_root




    def root(self):

        localctx = ExprParser.RootContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_root)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 4
            self.expr()
            self.state = 5
            self.match(ExprParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NUM(self):
            return self.getToken(ExprParser.NUM, 0)

        def IDENTIFICADOR(self):
            return self.getToken(ExprParser.IDENTIFICADOR, 0)

        def getRuleIndex(self):
            return ExprParser.RULE_expr




    def expr(self):

        localctx = ExprParser.ExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_expr)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 7
            _la = self._input.LA(1)
            if not(_la==50 or _la==51):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





