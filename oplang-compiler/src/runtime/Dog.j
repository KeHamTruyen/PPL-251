.source Dog.java
.class public Dog
.super Animal

.method public <init>(I)V
.var 0 is this LDog; from Label0 to Label1
.var 1 is a I from Label0 to Label1
Label0:
	aload_0
	invokespecial Animal/<init>()V
	aload_0
	iload_1
	putfield Animal/age I
	return
Label1:
.limit stack 2
.limit locals 2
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
