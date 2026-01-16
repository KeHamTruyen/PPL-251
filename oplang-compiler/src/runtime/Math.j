.source Math.java
.class public Math
.super java/lang/Object

.method public static muladd(IF)F
.var 0 is x I from Label0 to Label1
.var 1 is y F from Label0 to Label1
Label0:
	iload_0
	i2f
	fload_1
	fmul
	freturn
Label1:
.limit stack 2
.limit locals 2
.end method

.method public <init>()V
.var 0 is this LMath; from Label0 to Label1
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
