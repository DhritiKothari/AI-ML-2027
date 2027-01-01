#print twinkle twinkle start as a poem in python
"""
print('''Twinkle, twinkle, little star
How I wonder what you are
Up above the world so high
Like a diamond in the sky
Twinkle, twinkle, little star
How I wonder what you are
When the blazing sun has gone
When he nothing shines upon
Then you show your little light
Twinkle, twinkle, all the night
Twinkle, twinkle, little star
How I wonder what you are
Then the traveller in the dark
Thanks you for your tiny spark
He could not see which way to go
If you did not twinkle so
Twinkle, twinkle, little star
How I wonder what you are
In the dark blue sky you keep
And often through my curtains peep
For you never shut your eye
'Til the sun is in the sky
Twinkle, twinkle, little star
How I wonder what you are
As your bright and tiny spark
Lights the traveller in the dark
Though I know not what you are
Twinkle, twinkle, little star
Twinkle, twinkle, little star
How I wonder what you are''')

"""
#extrenal module to perform an operation
"""
import pyttsx3
engine = pyttsx3.init()

# For Mac, If you face error related to "pyobjc" when running the `init()` method :
# Install 9.0.1 version of pyobjc : "pip install pyobjc>=9.0.1"

engine.say("My name is Dhriti Kothari Jain")
engine.runAndWait()
"""
#print contents of a directory using the os module
""" 
import os
# Specify the directory path (use '.' for the current directory)
directory_path = "."
# Get the list of all files and directories
contents = os.listdir(directory_path)
for item in contents:
  print(item)
"""