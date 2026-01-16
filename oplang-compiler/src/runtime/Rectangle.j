.source Rectangle.java
.class public Rectangle
.super java/lang/Object
.field width I
.field height I

.method public <init>(II)V
.var 0 is this LRectangle; from Label0 to Label1
.var 1 is w I from Label0 to Label1
.var 2 is h I from Label0 to Label1
Label0:
	aload_0
	invokespecial java/lang/Object/<init>()V
	aload_0
	iload_1
	putfield Rectangle/width I
	aload_0
	iload_2
	putfield Rectangle/height I
	return
Label1:
.limit stack 2
.limit locals 3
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
