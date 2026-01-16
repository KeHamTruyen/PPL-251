.source Calculator.java
.class public Calculator
.super java/lang/Object

.method public static factorial(I)I
.var 0 is n I from Label0 to Label1
Label0:
.var 1 is result I from Label0 to Label1
	iconst_1
	istore_1
.var 2 is i I from Label0 to Label1
	iconst_0
	istore_2
	iconst_1
	istore_2
Label4:
	iload_2
	iload_0
	if_icmpgt Label3
	iload_1
	iload_2
	imul
	istore_1
Label2:
	iload_2
	iconst_1
	iadd
	istore_2
	goto Label4
Label3:
	iload_1
	ireturn
Label1:
.limit stack 3
.limit locals 3
.end method

.method public <init>()V
.var 0 is this LCalculator; from Label0 to Label1
Label0:
	aload_0
	invokespecial java/lang/Object/<init>()V
	return
Label1:
.limit stack 1
.limit locals 1
.end method

.method public static main([Ljava/lang/String;)V
.var 0 is args [Ljava/lang/String; from Label0 to Label1
Label0:
	invokestatic Main/main()V
	return
Label1:
.limit stack 0
.limit locals 1
.end method
