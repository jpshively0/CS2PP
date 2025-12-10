

#Exercise Write function

#def function():
    #f=(x**3+y)/z
    #return f


#provides documentation on built in functions of python
help(pow)


#A docstring is a string literal that occurs as the first statement in a module, function, class, or method definition. Such a docstring becomes the __doc__ special attribute of that object."
def function(x, y, z):
    """
    Computes an invented example function with 3 parameters.
    
    Parameters
    ----------
    x : int or float
        First parameter.
    y : int or float
        Second parameter.
    z : int or float
        Third parameter
        
    Returns
    -------
    (x**3 + y) / z : float
        Function result.       
    
    """
    return (x**3 + y) / z


