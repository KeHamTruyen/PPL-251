.source Mixed.java
.class public Mixed
.super java/lang/Object
.field static staticVar I
.field instanceVar I

.method public <init>()V
.var 0 is this LMixed; from Label0 to Label1
Label0:
	aload_0
	invokespecial java/lang/Object/<init>()V
	aload_0
	sipush 200
	putfield Mixed/instanceVar I
	return
Label1:
.limit stack 2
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
