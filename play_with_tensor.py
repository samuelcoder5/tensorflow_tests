import tensorflow as tf

var1 = tf.constant(5)

var2 = tf.constant(2)

var3 = tf.add(5,2)

tf.Session().run(var3)

with tf.Session as sess:

  sess.run(var3)
