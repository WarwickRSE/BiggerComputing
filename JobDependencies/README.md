# An Example Restartable Job

Here we show an example of a program that can be restarted automatically
by submitting the job and then a continuation .....

afterok
afternotok 
....

## About the Program

The underlying code estimates the value for pi (3.14159) using a very simple,
and fairly intuitive, algorithm.

If I draw a square, with sides of length 2 (cm, inches, angstrom, km etc), and
draw a circle inside it as big as possible (so diameter of 2, radius of 1), then:

Area of square  = 2 * 2
                = 4

Area of circle  = pi * 1^2
                = pi

I throw darts at my square over and over. They all land inside the square
and cover it uniformly. Then the fraction which fall inside the circle is
the ratio of the areas:

![A circle, drawn inside a square, and spotted with some darts](./Darts.png)

Fraction = pi / 4

Now I can just count the total darts and the number inside the circle and
approximate pi. The more we throw, the better we get. After about a million
we are doing pretty well!

The program runs this approximation, but sometimes it does not quite reach a
stable, converged state. So we need to run a bit longer. It..... TBA TBA


