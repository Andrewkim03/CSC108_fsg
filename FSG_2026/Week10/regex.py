import doctest

def is_valid_id(user_id: str) -> bool:
    """Return True if <user_id> starts with a letter and 
    contains only lowercase letters and numbers. Otherwise return False.
    
    Precondition: user_id is a non-empty string.
    
    >>> is_valid_id("u123")
    True
    >>> is_valid_id("123u")
    False
    >>> is_valid_id("U123")
    False
    >>> is_valid_id("")
    False
    """
    if not user_id:
        return False
    
    # Check if first character is a lowercase letter
    if not ('a' <= user_id[0] <= 'z'):
        return False
        
    # Check remaining characters
    for char in user_id[1:]:
        if not (('a' <= char <= 'z') or ('0' <= char <= '9')):
            return False
            
    return True

if __name__ == '__main__':
    doctest.testmod(verbose=True)