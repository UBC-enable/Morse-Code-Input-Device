# AeroMorse morse_map.py — Generated from Morse Code Translation.docx
# Compatible with AeroMorse CircuitPython firmware (https://github.com/jlubin2001/AeroMorse)
# Copy this file to the CIRCUITPY drive as morse_map.py to activate.
"""
morse_map.py — Custom code set generated from Morse Code Translation.docx.

Notes on transcription:
  • All codes from the document (Sticky Keys, Command Codes, Mouse Control,
    Number Mode, Standard Characters, and Keyboard Extensions) are mapped using
    AeroMorse's [length][0b...] binary encoding (0 = dot ●, 1 = dash -).
  • Mouse Mode (--.-.) and Number Mode (-...-) are routed to Group 2 and
    Group 3 respectively so their short 1–4 symbol codes do not collide with
    standard letters in Group 1.
  • Duplicate codes in the source table:
      - `------` appears for both Down Arrow and backtick (`). Resolved in
        favor of Keycode.DOWN_ARROW (backtick is included as a commented option).
      - `●●-●--` (..-.--) appears for both Left Window and an unnamed key next
        to Application Key. Mapped to Keycode.LEFT_GUI.
      - `<` (●-●●●-) and `>` (--●●-●) appear twice in Keyboard Extensions with
        identical codes; mapped cleanly once each.
  • Mouse Mode "Stop" (● or -) is handled automatically by AeroMorse whenever
    you tap a movement/click code or the repeat code (.-. / .-..-.) while moving,
    so ● and - remain mapped to Move Right and Move Left.
  • Reference timing & audio settings from document header (configure in config.py):
      Dot/Dash: 0.30s | End of Char: 0.10s | Valid Delay: 0.09s
      Dot/Dash Freq: 821 Hz (0.10s) | Error Freq: 93 Hz (0.050s)
"""

from adafruit_hid.keycode import Keycode
from adafruit_hid.consumer_control_code import ConsumerControlCode


class CC:
    """Marks a value as a media / app-launcher key (USB HID Consumer Control),
    so code.py sends it to the right device. Use CC(ConsumerControlCode.MUTE)."""
    __slots__ = ('code',)
    def __init__(self, code):
        self.code = code


def _cc(name, usage_id):
    """An app-launcher / media key by NAME, for use in ANY group, e.g.
        gN[length][0b...] = _cc('AL_CALCULATOR', 0x192)
    Older key libraries lack the AL_* names, so the raw code from the USB
    standard is given as well and used when the name is missing."""
    return CC(getattr(ConsumerControlCode, name, usage_id))


groups = {}


def init_group():
    return {1: {}, 2: {}, 3: {}, 4: {}, 5: {}, 6: {}, 7: {}, 8: {}}


############################################
# Secret macros (passwords / personal details) — usable in ANY group
############################################
class Secret:
    """Marker for a private value. code.py looks up `key` when the pattern is
    used, so the value is never stored in (or shown from) this file."""
    __slots__ = ('key', 'placeholder')
    def __init__(self, key, placeholder):
        self.key = key
        self.placeholder = placeholder


def _secret(key, placeholder=None):
    """Pattern types the secret stored under `key`, or `placeholder` if it
    isn't set. The second argument is optional."""
    if placeholder is None:
        placeholder = '(set %s in AeroMorse Secrets)' % key
    return Secret(key, placeholder)


############################################
# Group 0 — Always Available (group toggles & device commands)
############################################
g0 = init_group()
g0[8][0b00000000] = "group 1"   # ........  -> Keyboard (Main)
g0[8][0b00000001] = "group 4"   # .......-  -> Scanning / Switch Control
g0[8][0b00000011] = "group 5"   # ......--  -> Media
g0[8][0b00000111] = "group 6"   # .....---  -> Group 6 (custom)
g0[8][0b00001111] = "group 3"   # ....----  -> Number Mode
g0[8][0b00011111] = "group 7"   # ...-----  -> Group 7 (custom)
g0[8][0b00111111] = "group 8"   # ..------  -> Group 8 (custom)
g0[8][0b01111111] = "group 9"   # .-------  -> Group 9 — Switch (no Morse)
g0[8][0b11111111] = "group 2"   # --------  -> Mouse Mode
g0[8][0b11110000] = "group 4"   # ----....  -> Scanning / Switch Control (alt)

# Global device commands
g0[7][0b1010010]  = "devicereset"   # -.-..-.   restart the device
g0[8][0b00010010] = "version"       # ...-..-.  show start-up screen
groups[0] = g0


############################################
# Group 1 — Keyboard (Main Code Set from Document)
############################################
g1 = init_group()

# ── Command Codes ────────────────────────────────────────────────────────
g1[5][0b11010]  = "group 2"       # --.-.   Mouse Mode On/Off (mr)
g1[5][0b10001]  = "group 3"       # -...-   Number Mode On/Off
g1[6][0b110000] = Keycode.GUI     # --....  Start Menu
# Note: Keypad Mode (-.--..), Change Code Set (---.-), and Sound On/Off (.-.-..)
# are host/hardware-specific commands not natively implemented in AeroMorse.

# ── Standard Characters: Letters (A–Z) ───────────────────────────────────
g1[2][0b01]   = 'a'    # ●-
g1[4][0b1000] = 'b'    # -●●●
g1[4][0b1010] = 'c'    # -●-●
g1[3][0b100]  = 'd'    # -●●
g1[1][0b0]    = 'e'    # ●
g1[4][0b0010] = 'f'    # ●●-●
g1[3][0b110]  = 'g'    # --●
g1[4][0b0000] = 'h'    # ●●●●
g1[2][0b00]   = 'i'    # ●●
g1[4][0b0111] = 'j'    # ●---
g1[3][0b101]  = 'k'    # -●-
g1[4][0b0100] = 'l'    # ●-●●
g1[2][0b11]   = 'm'    # --
g1[2][0b10]   = 'n'    # -●
g1[3][0b111]  = 'o'    # ---
g1[4][0b0110] = 'p'    # ●--●
g1[4][0b1101] = 'q'    # --●-
g1[3][0b010]  = 'r'    # ●-●
g1[3][0b000]  = 's'    # ●●●
g1[1][0b1]    = 't'    # -
g1[3][0b001]  = 'u'    # ●●-
g1[4][0b0001] = 'v'    # ●●●-
g1[3][0b011]  = 'w'    # ●--
g1[4][0b1001] = 'x'    # -●●-
g1[4][0b1011] = 'y'    # -●--
g1[4][0b1100] = 'z'    # --●●

# ── Standard Characters: Numbers (0–9) ───────────────────────────────────
g1[5][0b01111] = '1'   # ●----
g1[5][0b00111] = '2'   # ●●---
g1[5][0b00011] = '3'   # ●●●--
g1[5][0b00001] = '4'   # ●●●●-
g1[5][0b00000] = '5'   # ●●●●●
g1[5][0b10000] = '6'   # -●●●●
g1[5][0b11000] = '7'   # --●●●
g1[5][0b11100] = '8'   # ---●●
g1[5][0b11110] = '9'   # ----●
g1[5][0b11111] = '0'   # -----

# ── Standard Characters: Spacing & Punctuation ───────────────────────────
g1[4][0b0011]   = Keycode.SPACE       # ●●--    space
g1[4][0b1111]   = Keycode.BACKSPACE   # ----    backspace
g1[6][0b010101] = '.'                 # ●-●-●-  period
g1[6][0b110011] = ','                 # --●●--  comma
g1[6][0b001100] = '?'                 # ●●--●●  ?
g1[6][0b010011] = '!'                 # ●-●●--  !

# ── Sticky Keys (Modifiers) ──────────────────────────────────────────────
g1[5][0b00101]  = Keycode.LEFT_SHIFT     # ●●-●-   Left Shift
g1[6][0b011101] = Keycode.RIGHT_SHIFT    # ●---●-  Right Shift
g1[5][0b01011]  = Keycode.LEFT_ALT       # ●-●--   Left ALT
g1[6][0b001101] = Keycode.RIGHT_ALT      # ●●--●-  Right ALT
g1[5][0b10101]  = Keycode.LEFT_CONTROL   # -●-●-   Left CTRL
g1[6][0b110101] = Keycode.RIGHT_CONTROL  # --●-●-  Right CTRL
g1[6][0b001011] = Keycode.LEFT_GUI       # ●●-●--  Left Window
g1[6][0b101011] = Keycode.RIGHT_GUI      # -●-●--  Right Window
g1[6][0b100011] = Keycode.APPLICATION    # -●●●--  Application Key

# ── Keyboard Extensions: Editing & Navigation ────────────────────────────
g1[4][0b0101]   = Keycode.ENTER          # ●-●-    Enter (ent)
g1[5][0b00100]  = Keycode.ESCAPE         # ●●-●●   Esc (ere)
g1[5][0b10010]  = Keycode.DELETE         # -●●-●   Delete (dte)
g1[5][0b01001]  = Keycode.INSERT         # ●-●●-   Insert (au)
g1[5][0b10110]  = Keycode.TAB            # -●--●   Tab (tan)
g1[6][0b000010] = Keycode.HOME           # ●●●●-●  Home (hn)
g1[5][0b10100]  = Keycode.END            # -●-●●   End (nd)
g1[6][0b111001] = Keycode.PAGE_UP        # ---●●-  Page Up
g1[6][0b111010] = Keycode.PAGE_DOWN      # ---●-●  Page Down
g1[6][0b111101] = Keycode.LEFT_ARROW     # ----●-  Left Arrow
g1[6][0b111110] = Keycode.RIGHT_ARROW    # -----●  Right Arrow
g1[6][0b111100] = Keycode.UP_ARROW       # ----●●  Up Arrow
g1[6][0b111111] = Keycode.DOWN_ARROW     # ------  Down Arrow (collides with ` oo)
# g1[6][0b111111] = '`'                  # ------  Backtick (oo) — uncomment to override Down Arrow

# ── Keyboard Extensions: Symbols & Punctuation ─────────────────────────
g1[6][0b101010] = ':'   # -●-●-●  cn
g1[5][0b00010]  = ';'   # ●●●-●   sn
g1[6][0b010001] = '<'   # ●-●●●-  la
g1[6][0b110010] = '>'   # --●●-●  zn / gr
g1[5][0b11011]  = '"'   # --●--   qt
g1[5][0b11001]  = '/'   # --●●-   zt
g1[6][0b100000] = '\\'  # -●●●●●  bs
g1[5][0b01110]  = '@'   # ●---●   atn
g1[5][0b10111]  = '#'   # -●---   no
g1[6][0b101001] = '^'   # -●-●●-  Ca
g1[5][0b01101]  = '='   # ●--●-   eq
g1[6][0b011010] = '%'   # ●--●-●  pn
g1[5][0b01100]  = '+'   # ●--●●   pe
g1[4][0b1110]   = '-'   # ---●    mn
g1[5][0b01000]  = '*'   # ●-●●●   as
g1[6][0b000110] = '('   # ●●●--●  sg
g1[6][0b100110] = ')'   # -●●--●  dg
g1[6][0b001000] = '['   # ●●-●●●  us
g1[6][0b101000] = ']'   # -●-●●●  ks
g1[6][0b001110] = '{'   # ●●---●  ug
g1[6][0b101110] = '}'   # -●---●  kg
g1[6][0b100010] = '$'   # -●●●-●  dr
g1[6][0b110001] = '~'   # --●●●-  tda
g1[5][0b00110]  = '_'   # ●●--●   un
g1[6][0b000100] = '|'   # ●●●-●●  vi
g1[5][0b10011]  = '&'   # -●●--   xt

# ── Keyboard Extensions: Function Keys (F1–F12) ──────────────────────────
g1[6][0b001111]  = Keycode.F1    # ●●----   e1
g1[6][0b000111]  = Keycode.F2    # ●●●---   e2
g1[6][0b000011]  = Keycode.F3    # ●●●●--   e3
g1[6][0b000001]  = Keycode.F4    # ●●●●●-   e4
g1[6][0b000000]  = Keycode.F5    # ●●●●●●   e5
g1[6][0b010000]  = Keycode.F6    # ●-●●●●   e6
g1[6][0b011000]  = Keycode.F7    # ●--●●●   e7
g1[6][0b011100]  = Keycode.F8    # ●---●●   e8
g1[6][0b011110]  = Keycode.F9    # ●----●   e9
g1[6][0b011111]  = Keycode.F10   # ●-----   e0
g1[7][0b1011111] = Keycode.F11   # -●-----  t1
g1[7][0b1001111] = Keycode.F12   # -●●----  t2

# ── Keyboard Extensions: Lock & System Keys ──────────────────────────────
g1[6][0b000101] = Keycode.SCROLL_LOCK               # ●●●-●-  Scroll Lock (sk)
g1[6][0b100001] = Keycode.PRINT_SCREEN              # -●●●●-  Prt Sc (du)
g1[6][0b001010] = Keycode.CAPS_LOCK                 # ●●-●-●  Caps Lock (ic)
g1[6][0b100100] = Keycode.KEYPAD_NUMLOCK            # -●●-●●  Num Lock (nl)
g1[6][0b101101] = Keycode.ALT, Keycode.PRINT_SCREEN # -●--●-  Sys Req (kk)
g1[6][0b011001] = Keycode.PAUSE                     # ●--●●-  Pause (pa)

groups[1] = g1


############################################
# Group 2 — Mouse Mode (Mouse Control Codes from Document)
############################################
g2 = init_group()

# Toggle Mouse Mode Off (Exit back to Group 1)
g2[5][0b11010] = "group 1"         # --●-●   Exit mouse mode (mr)

# Cardinal Movement
g2[1][0b0]     = "mmove 1 0 0"     # ●       Move right
g2[1][0b1]     = "mmove -1 0 0"    # -       Move left
g2[2][0b00]    = "mmove 0 -1 0"    # ●●      Move up
g2[2][0b11]    = "mmove 0 1 0"     # --      Move down

# Diagonal Movement
g2[4][0b0011]  = "mmove -1 -1 0"   # ●●--    Move up & left
g2[4][0b0000]  = "mmove 1 -1 0"    # ●●●●    Move up & right
g2[4][0b1111]  = "mmove -1 1 0"    # ----    Move down & left
g2[4][0b1100]  = "mmove 1 1 0"     # --●●    Move down & right

# Mouse Clicks & Drag Holds
g2[2][0b10]    = "mclick left 1"   # -●      Click left switch
g2[3][0b110]   = "mclick left 2"   # --●     Double-click left switch
g2[3][0b111]   = "mdrag left"      # ---     Click & hold left switch
g2[2][0b01]    = "mclick right 1"  # ●-      Click right switch
g2[3][0b001]   = "mclick right 2"  # ●●-     Double-click right switch
g2[3][0b000]   = "mdrag right"     # ●●●     Click & hold right switch

# Continuous Movement / Stop
g2[3][0b010]    = "repeat"         # ●-●     Keep moving / stop
g2[6][0b010010] = "repeat"         # ●-●●-●  Keep moving / stop (alt)

groups[2] = g2


############################################
# Group 3 — Number Mode (Number Mode Codes from Document)
############################################
g3 = init_group()

# Toggle Number Mode Off (Exit back to Group 1)
g3[5][0b10001]  = "group 1"        # -●●●-   Number Mode On/Off

# Digits 0–9
g3[1][0b0]      = '1'              # ●
g3[1][0b1]      = '2'              # -
g3[2][0b01]     = '3'              # ●-
g3[2][0b00]     = '4'              # ●●
g3[2][0b10]     = '5'              # -●
g3[2][0b11]     = '6'              # --
g3[3][0b011]    = '7'              # ●--
g3[3][0b001]    = '8'              # ●●-
g3[3][0b000]    = '9'              # ●●●
g3[3][0b100]    = '0'              # -●●

# Math Operators, Enter & Decimal Point
g3[3][0b110]    = '+'              # --●
g3[3][0b111]    = '-'              # ---
g3[3][0b101]    = '/'              # -●-
g3[3][0b010]    = '*'              # ●-●
g3[4][0b0101]   = Keycode.ENTER    # ●-●-
g3[6][0b010101] = '.'              # ●-●-●-

groups[3] = g3


############################################
# Group 4 — Scanning (Switch Control on iOS / Android) [AeroMorse extra]
############################################
g4 = init_group()
g4[1][0b0]   = Keycode.ENTER   # ●
g4[1][0b1]   = Keycode.SPACE   # -
g4[2][0b00]  = Keycode.F3      # ●●
g4[2][0b01]  = Keycode.F4      # ●-
g4[2][0b10]  = Keycode.F5      # -●
g4[2][0b11]  = Keycode.F6      # --
g4[3][0b000] = Keycode.F7      # ●●●
g4[3][0b001] = Keycode.F8      # ●●-
g4[3][0b010] = Keycode.F9      # ●-●
g4[3][0b011] = Keycode.F10     # ●--
g4[3][0b100] = Keycode.F11     # -●●
g4[3][0b101] = Keycode.F12     # -●-
groups[4] = g4


############################################
# Group 5 — Media (USB HID Consumer Controls) [AeroMorse extra]
############################################
g5 = init_group()
g5[1][0b0]    = CC(ConsumerControlCode.PLAY_PAUSE)            # ●
g5[1][0b1]    = CC(ConsumerControlCode.MUTE)                  # -
g5[2][0b00]   = CC(ConsumerControlCode.VOLUME_DECREMENT)      # ●●
g5[2][0b01]   = CC(ConsumerControlCode.SCAN_NEXT_TRACK)       # ●-
g5[2][0b10]   = CC(ConsumerControlCode.SCAN_PREVIOUS_TRACK)   # -●
g5[2][0b11]   = CC(ConsumerControlCode.VOLUME_INCREMENT)      # --
g5[3][0b000]  = CC(ConsumerControlCode.STOP)                  # ●●●
g5[3][0b001]  = CC(ConsumerControlCode.REWIND)                # ●●-
g5[3][0b010]  = CC(ConsumerControlCode.FAST_FORWARD)          # ●-●
g5[3][0b011]  = CC(ConsumerControlCode.BRIGHTNESS_INCREMENT)  # ●--
g5[3][0b100]  = CC(ConsumerControlCode.BRIGHTNESS_DECREMENT)  # -●●
g5[3][0b101]  = CC(ConsumerControlCode.EJECT)                 # -●-
g5[4][0b1010] = _cc('AL_CALCULATOR',            0x192)      # -●-●  Calculator
g5[4][0b0010] = _cc('AL_LOCAL_MACHINE_BROWSER', 0x194)      # ●●-●  File explorer
g5[4][0b1000] = _cc('AL_INTERNET_BROWSER',      0x196)      # -●●●  Web browser
g5[4][0b0100] = _cc('AL_EMAIL_READER',          0x18A)      # ●-●●  Email
groups[5] = g5


############################################
# Groups 6, 7, 8 — Custom User Groups [AeroMorse extra]
############################################
# Pre-populated with standard A-Z and 0-9 for easy macro customization.
for grp_idx in (6, 7, 8):
    g_custom = init_group()
    for length in range(1, 6):
        for pattern, val in g1[length].items():
            if isinstance(val, str) and len(val) == 1 and val.isalnum():
                g_custom[length][pattern] = val
    groups[grp_idx] = g_custom


############################################
# Group 9 — Switch Group (no Morse decoding)
############################################
groups[9] = init_group()
