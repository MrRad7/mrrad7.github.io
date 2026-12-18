# Python program showing the parts of RSA crypto
# 2/11/2026
#
import sys


def check_prime(n):
    '''We iterate only up to the square root of n because if n has any divisor greater than its square root, there must also be a corresponding divisor smaller than the square root. So, checking beyond sqrt(n) is unnecessary and would only waste computation.'''
    if n <= 1:
        return False
    else:
        is_prime = True  # Flag variable
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                return False
            
        return True
    
    
def compute_d(e, phi_n):
    ''' (d * e) % phi_n = 1 '''
    
    d = 0
    
    for d in range(phi_n):
        #print(d)
        if ((d * e) % phi_n == 1):
            #print(f"d is {d}")
            break
        
    
    return d


def compute_gcd(a, b):
    '''Euclidean algorthim for finding greatest common divisor.'''
    
    
    while (b != 0):
        a = a % b  #a mod b
        
        #swap a and b
        temp = b
        b = a
        a = temp
    
    return a


def choose_e(phi_n):
    '''choose e  (1 < e < phi_n  AND  gcd of e and phi_n = 1)'''
    gcd = 0 #just to start
    
    e = 2 #starting value > 1
    
    while (e < phi_n) and (gcd != 1):       
        gcd = compute_gcd(e, phi_n)
        if gcd == 1:
            #print("GOOD")
            break
        e += 1
    
    #print(f"GCD of {e}  and  {phi_n}  is {gcd}")
    
    return e


def encrypt(m,e, n):
    ''' c = m^e  (mod n) '''
    c = m**e % n
    return c


def decrypt(c, d, n):
    ''' m = c^d (mod n) '''
    m = c**d % n
    return m

# Main code section
if __name__ == "__main__":
    # Step 1: Get 2 prime numbers
    print("Time to select two prime numbers.")
    p = input("Enter the first prime number (P): ") or "11"
    q = input("Enter the second prime number (Q): ") or "31"

    #cast to integers, just to be safe.
    p = int(p)
    q = int(q)
    
    if not check_prime(p):
        print(f"Value given for P of {p} is not prime, exiting.")
        sys.exit()
        
    if not check_prime(q):
        print(f"Value given for Q of {q} is not prime, exiting.")
        sys.exit()
    
    #print(p, q)

    # Step 2: Compute n
    n = p * q
    
    print(f"N is computed as P * Q   so  {p} * {q} = {n}")
    
    # Step 3: Compute phi_n
    phi_n = (p - 1) * (q - 1)
    
    print(f"Phi-N is {phi_n}")
    
    if (phi_n < 128):
        print("ERROR: Please choose larger prime numbers for this to work.")
        print("Phi-N must be larger than 128.")
        sys.exit() 
    
    # Step 4: Choose the exponent used to encrypt
    #choose e  (1 < e < phi_n  AND  gcd of e and phi_n = 1)
    e = choose_e(phi_n)
    print(f"E is {e}")
    
    # Step 5: Choose the exponent use to decrypt
    # (d * e) % phi_n = 1
    d = compute_d(e, phi_n)
    print(f"D is {d}")
    
    # Now you can encrypt and decrypt messages!
    
    message = 65
    message = input("Enter the message: ") or "A"
    
    char_list = list(message) #list of each character in the string
    
    
    for c in char_list:
        c = ord(c)
        ciphertext = encrypt(c, e, n)
        
        print(f"Message: {c}   Ciphertext: {ciphertext}")
        
        plaintext = decrypt(ciphertext, d, n)
        plaintext = chr(plaintext)
        
        print(f"Ciphertext: {ciphertext}  Plaintext: {plaintext}")
    
    