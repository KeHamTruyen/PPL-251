.source Main.java
.class public Main
.super java/lang/Object

.method public static main()V
Label0:
	invokestatic Concat/ab()Ljava/lang/String;
	invokestatic io/writeStr(Ljava/lang/String;)V
	return
Label1:
.limit stack 1
.limit locals 0
.end method

.method public <init>()V
.var 0 is this LMain; from Label0 to Label1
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
