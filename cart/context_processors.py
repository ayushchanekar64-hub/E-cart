from .cart import Cart


def cart(request):
    try:
        return {'cart': Cart(request)}
    except AttributeError:
        # Handle cases where request doesn't have session (like in tests)
        return {'cart': None}
