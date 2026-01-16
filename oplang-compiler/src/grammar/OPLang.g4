grammar OPLang;

@lexer::header {
from lexererr import *
}

@lexer::members {
def emit(self):
    tk = self.type
    if tk == self.UNCLOSE_STRING:       
        result = super().emit();
        raise UncloseString(result.text);
    elif tk == self.ILLEGAL_ESCAPE:
        result = super().emit();
        raise IllegalEscape(result.text);
    elif tk == self.ERROR_CHAR:
        result = super().emit();
        raise ErrorToken(result.text); 
    else:
        return super().emit();
}

options {
	language = Python3;
}

/* ---------------- Parser Rules ---------------- */

program: classDecl+ EOF;

classDecl: CLASS ID (EXTENDS ID)? LB memberDecl* RB;

memberDecl:
	attributeDecl
	| methodDecl
	| constructorDecl
	| destructorDecl;

attributeDecl: (STATIC? FINAL | FINAL? STATIC)? varType AMPERSAND attrInit (
		COMMA attrInit
	)* SEMICOLON
	| (STATIC? FINAL | FINAL? STATIC)? varType attrInit (
		COMMA attrInit
	)* SEMICOLON;

refInitMust: ID ASSIGN expr;

attrInit: ID (ASSIGN expr)?;

methodDecl: STATIC? returnType ID LP paramList? RP blockStmt;

constructorDecl: ID LP paramList? RP blockStmt;

destructorDecl: TILDE ID LP RP blockStmt;

returnType: varType AMPERSAND? | VOID;

varType: INT | FLOAT | BOOLEAN | STRING | ID | arrayType;

arrayType: (INT | FLOAT | BOOLEAN | STRING | ID) LSB INTLIT RSB;

paramList: param (SEMICOLON param)*;

param: varType AMPERSAND? idList;

idList: ID (COMMA ID)*;

/* Statements */
blockStmt: LB (varDecl | stmt)* RB;

varDecl:
	FINAL? varType AMPERSAND refInitMust (COMMA refInitMust)* SEMICOLON
	| FINAL? varType varInit (COMMA varInit)* SEMICOLON;

varInit: ID (ASSIGN expr)?;

stmt:
	assignStmt
	| ifStmt
	| forStmt
	| breakStmt
	| continueStmt
	| returnStmt
	| methodInvokeStmt
	| blockStmt;

assignStmt: lhs ASSIGN expr SEMICOLON;

lhs: ID | postfixExpr DOT ID | postfixExpr LSB expr RSB;

ifStmt: IF expr THEN stmt (ELSE stmt)?;

forStmt: FOR ID ASSIGN expr (TO | DOWNTO) expr DO stmt;

breakStmt: BREAK SEMICOLON;
continueStmt: CONTINUE SEMICOLON;
returnStmt: RETURN expr SEMICOLON;

methodInvokeStmt:
	// Allow chained calls with at least one method call, optional segments before and after
	// Examples: A.p(); obj.m().n()[i].k(); a.b().c().d();
	primary (LSB expr RSB | DOT ID (LP argList? RP)?)* DOT ID LP argList? RP (
		LSB expr RSB
		| DOT ID (LP argList? RP)?
	)* SEMICOLON;

/* --------- Expressions (đúng precedence & associativity) ---------- */

expr: relExpr;

relExpr:
	eqExpr (LT | LE | GT | GE) eqExpr // non-assoc
	| eqExpr;

eqExpr:
	andOrExpr (EQ | NEQ) andOrExpr // non-assoc
	| andOrExpr;

andOrExpr:
	andOrExpr (AND | OR) addExpr // left
	| addExpr;

addExpr:
	addExpr (ADD | SUB) mulExpr // left
	| mulExpr;

mulExpr:
	mulExpr (MUL | DIV | INTDIV | MOD) concatExpr // left
	| concatExpr;

concatExpr:
	concatExpr CONCAT unaryNot // left
	| unaryNot;

unaryNot:
	NOT unaryNot // '!' (thấp hơn unary +/-)
	| unarySign;

unarySign: (ADD | SUB) unarySign // unary +/-, cao nhất trong các unary
	| postfixExpr;

postfixExpr: primary ( LSB expr RSB | DOT ID (LP argList? RP)?)*;

primary:
	LP expr RP
	| NEW ID LP argList? RP
	| ID
	| THIS
	| literal;

argList: expr (COMMA expr)*;

literalNoArray: INTLIT | FLOATLIT | BOOLLIT | STRINGLIT | NIL;

/* Array literal: { lit , lit , ... } — non-empty, and NO nested arrays */
arrayLit: LB literalNoArray (COMMA literalNoArray)* RB;

/* Literal tổng quát (để dùng ở mọi nơi khác) */
literal: literalNoArray | arrayLit;

/* ---------------- Lexer Rules ---------------- */

BOOLLIT: TRUE | FALSE;

// Keywords
CLASS: 'class';
EXTENDS: 'extends';
STATIC: 'static';
FINAL: 'final';
VOID: 'void';
INT: 'int';
FLOAT: 'float';
BOOLEAN: 'boolean';
STRING: 'string';
IF: 'if';
THEN: 'then';
ELSE: 'else';
FOR: 'for';
TO: 'to';
DOWNTO: 'downto';
DO: 'do';
BREAK: 'break';
CONTINUE: 'continue';
RETURN: 'return';
NEW: 'new';
THIS: 'this';
NIL: 'nil';
TRUE: 'true';
FALSE: 'false';

// Operators
ADD: '+';
SUB: '-';
MUL: '*';
DIV: '/';
INTDIV: '\\';
MOD: '%';
EQ: '==';
NEQ: '!=';
LT: '<';
LE: '<=';
GT: '>';
GE: '>=';
AND: '&&';
OR: '||';
NOT: '!';
CONCAT: '^';
ASSIGN: ':=';
AMPERSAND: '&';
TILDE: '~';

// Separators
LP: '(';
RP: ')';
LB: '{';
RB: '}';
LSB: '[';
RSB: ']';
SEMICOLON: ';';
COLON: ':';
DOT: '.';
COMMA: ',';

// Literals

FLOATLIT:
	DIGIT+ '.' DIGIT* ([eE] [+-]? DIGIT+)? // có decimal part (có hoặc không exponent)
	| DIGIT+ [eE] [+-]? DIGIT+; // chỉ exponent, không decimal

fragment DIGIT: [0-9];
INTLIT: [0-9]+;
STRINGLIT: '"' StringChar* '"' {self.text = self.text[1:-1]};

fragment StringChar: ~["\r\n\\] | EscapeSequence;
fragment EscapeSequence: '\\' [bfnrt"\\];

// Identifiers
ID: [a-zA-Z_][a-zA-Z_0-9]*;

// Comments
BLOCK_COMMENT: '/*' .*? '*/' -> skip;
LINE_COMMENT: '#' ~[\r\n]* -> skip;

// Whitespace
WS: [ \t\f\r\n]+ -> skip;

// Error handling
UNCLOSE_STRING:
	'"' StringChar* ([\r\n] | EOF) {self.text = self.text[1:]};

ILLEGAL_ESCAPE:
	'"' StringChar* '\\' ~[bfnrt"\\] {self.text = self.text[1:]};

ERROR_CHAR: .;