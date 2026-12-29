msg_info = '''You're looking at one right now!

'''

msg_movement = '''gyro.straight() takes distance and velocity. It uses a gyro real-time...

'''

msg_sequencer = '''sequencers

'''

msg_tools = '''Placeholder

'''

def about():
    print('''
    
    SolarisLib is a library started by a little kid.

——  The boring stuff: ———————————————————————————————————————————————

    SolarisLib - Package, v.1.0 (Latest #1)
    Initial build © 2026 - @Fastysoda. All rights reserved.

    MIT License

    Copyright (c) 2027 [fullname]

    Permission is hereby granted, free of charge, to any person obtaining a copy
    of this software and associated documentation files (the "Software"), to deal
    in the Software without restriction, including without limitation the rights
    to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
    copies of the Software, and to permit persons to whom the Software is
    furnished to do so, subject to the following conditions:

    The above copyright notice and this permission notice shall be included in all
    copies or substantial portions of the Software.

    THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
    IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
    FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
    AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
    LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
    OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
    SOFTWARE.
   
    
    ''')

def glossary(command = None):

    KNOWLEDGE_BASE = {
        'info':        msg_info,
        'movement':    msg_movement,
        'sequencer':   msg_sequencer,
        'tools':       msg_tools
    }

    if command is None:
        print('Here is a list of all modules:')
        for name, description in KNOWLEDGE_BASE.items():
            print(name + ': ' + description)
        print('For reference, you may use this function as glossary( > specific-module < ) to search a specific module.')

    # If a specific module was given.
    else:
        clean_cmd = command.lower().strip()
        if clean_cmd in KNOWLEDGE_BASE:
            print(clean_cmd + ': ' + KNOWLEDGE_BASE[clean_cmd])
        else:
            print('Module `' + command + '` not found. \nIf you feel lazy, you can return nothing for a full list.')
