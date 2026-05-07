
# LSB Steganography
## How to Use
### Hiding a Message
Now Run the following command:

python imageLSB.py hide <input_image> <output_image> "<message_to_hide>"
Example:
python imageLSB.py hide cover.png cover_new.png "This is a secret message!"
- `cover.png`: Original image.
- `cover_new.png`: Image with the hidden message.

#### Retrieving a Message
Now Run the following command:
python imageLSB.py retrieve <input_image>
Example:
python imageLSB.py retrieve cover_new.png
- Outputs the hidden message.


##### Example Workflow
1. Hide a message:
   python imageLSB.py hide cover.png cover_new.png "Hello,i came to the world!"
2. Retrieve the message:
   
   python imageLSB.py retrieve cover_new.png
   - Output: `Hello,i came to the world!`
