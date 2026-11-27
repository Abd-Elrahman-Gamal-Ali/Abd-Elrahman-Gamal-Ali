"""English voice-over script. Each key is one narration segment used by scene.py."""

NARRATION = {
    # ---------------- Part 1: geometric meaning ----------------
    "intro": "Hello everyone. In this lesson, we will explore the geometric meaning "
             "of the derivative of a function at a point.",
    "curve": "Here we have the graph of a function, f of x, shown in red.",
    "point": "Let's pick a value on the x axis, x equals a, and move up to the "
             "corresponding point on the curve.",
    "tangent": "Now, draw the straight line that just touches the curve at this point. "
               "This line is called the tangent line at x equals a.",
    "line_eq": "Like any straight line, the tangent has an equation of the form, "
               "y equals m x plus c. Here, m is the slope, and c is the y intercept.",
    "key": "And here is the key idea. The slope of this tangent line is exactly the "
           "derivative of the function at that point. In other words, m equals f prime of a.",
    "moving": "Watch what happens as the point moves along the curve. The tangent line "
              "changes direction, and its slope is always equal to the derivative at that point. "
              "Where the curve is steep, the derivative is large. "
              "Where the curve is flatter, the derivative is small.",
    "remember": "So remember. f prime of a equals the slope of the tangent line at x equals a.",
    "recipe": "This gives us a simple recipe for finding the equation of a tangent. "
              "First, differentiate to get y prime. "
              "Second, substitute x equals a to find the slope, m. "
              "Third, substitute the point into y equals m x plus c, to find c.",

    # ---------------- Problem 12, question 1 ----------------
    "p1_q": "Now let's solve problem twelve. Question one. Write the equation of the tangent "
            "to the curve, y equals x squared plus the natural log of x, at the point one, one.",
    "p1_diff": "First, we differentiate. The derivative of x squared is two x, and the "
               "derivative of the natural log of x is one over x. "
               "So, y prime equals two x plus one over x.",
    "p1_slope": "Next, we put x equals one, to find the slope. "
                "y prime of one equals two times one, plus one over one, which equals three.",
    "p1_eq": "So, the equation of the tangent is y equals three x plus c. "
             "We still need to find c.",
    "p1_c": "To find c, we substitute by the point one, one. "
            "One equals three times one, plus c. So, c equals negative two.",
    "p1_ans": "Therefore, the equation of the tangent is, y equals three x minus two.",
    "p1_graph": "Let's check this on the graph. Here is the curve, y equals x squared plus "
                "the natural log of x. And here is the line, y equals three x minus two. "
                "It touches the curve exactly at the point one, one.",

    # ---------------- Problem 12, question 2 ----------------
    "p2_q": "Question two. At what point does a tangent with slope three touch the curve, "
            "y equals e to the two x, minus two e to the x, plus three x?",
    "p2_idea": "This time, the slope is given, and we need to find the point. "
               "Remember, the slope of the tangent equals the derivative. "
               "So, we start by finding y prime.",
    "p2_diff": "The derivative of e to the two x is two e to the two x. "
               "The derivative of two e to the x is two e to the x. "
               "And the derivative of three x is three. "
               "So, y prime equals two e to the two x, minus two e to the x, plus three.",
    "p2_set": "Now, we set the derivative equal to the given slope, three.",
    "p2_sub": "Subtracting three from both sides, we get two e to the two x, "
              "minus two e to the x, equals zero.",
    "p2_fact": "Next, we take two e to the x as a common factor. "
               "This gives two e to the x, times, e to the x minus one, equals zero.",
    "p2_x": "Since e to the x is never zero, we must have e to the x minus one equals zero. "
            "So, e to the x equals one, which means x equals zero.",
    "p2_y": "To find the y coordinate, we substitute x equals zero in the equation of the curve. "
            "y equals e to the zero, minus two e to the zero, plus zero. "
            "That is one minus two, which equals negative one.",
    "p2_ans": "Therefore, the tangent with slope three touches the curve at the point, "
              "zero, negative one.",
    "p2_graph": "On the graph, you can see the tangent line with slope three, touching the "
                "curve at the point zero, negative one. Its equation is y equals three x minus one.",

    # ---------------- Summary ----------------
    "outro": "To summarize. The derivative at a point gives the slope of the tangent line there. "
             "If you know the point, differentiate and substitute to find the slope. "
             "If you know the slope, set the derivative equal to it, and solve for the point. "
             "Thank you for watching.",
}
