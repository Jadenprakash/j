def square_filter(start, end):
    squares = [x**2 for x in range(start, end+1)]
    odd_squares = [sq for sq in squares if sq % 2 != 0]
    even_squares = [sq for sq in squares if sq % 2 == 0]
    
    print("Squares:", squares)
    print("Odd squares:", odd_squares)
    print("Even squares:", even_squares)

square_filter(1, 10)
