from PIL import Image
import sys

def hide_message(image_name, message, output_image_name):
    image = Image.open(image_name)
    binary_message = ''.join([format(ord(char), '08b') for char in message]) + '00000000' 
    message_index = 0
    pixels = list(image.getdata())
    new_pixels = []
    
    for pixel in pixels:
        new_pixel = []
        for value in pixel:
            if message_index < len(binary_message):
                new_pixel.append((value & ~1) | int(binary_message[message_index]))
                message_index += 1
            else:
                new_pixel.append(value)
        new_pixels.append(tuple(new_pixel))
    
    image.putdata(new_pixels)
    image.save(output_image_name)
    print(f"Message hidden. Saved as {output_image_name}")

def retrieve_message(image_name):
    image = Image.open(image_name)
    pixels = list(image.getdata())
    binary_message = ''
    
    for pixel in pixels:
        for value in pixel:
            binary_message += str(value & 1)
    
    message = ''
    for i in range(0, len(binary_message), 8):
        char = binary_message[i:i + 8]
        if char == '00000000':  
            break
        message += chr(int(char, 2))
    
    print(f"Hidden message: {message}")

if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("Usage: python imageLSB.py <hide/retrieve> <image_name> [message]")
        sys.exit(1)
    
    option = sys.argv[1].lower()
    image_name = sys.argv[2]
    
    if option == "hide":
        if len(sys.argv) < 5:
            print("Usage: python imageLSB.py hide <image_name> <output_image_name> <message>")
            sys.exit(1)
        output_image_name = sys.argv[3]
        message = ' '.join(sys.argv[4:])
        hide_message(image_name, message, output_image_name)
    elif option == "retrieve":
        retrieve_message(image_name)
    else:
        print("Invalid option. Use 'hide' or 'retrieve'.")
