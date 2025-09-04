import pyfiglet
from termcolor import colored

font = 'standard'
figlet = pyfiglet.Figlet(font=font)

# Generate ASCII art lines
echo_lines = figlet.renderText("Echo").splitlines()
mind_lines = figlet.renderText("Mind").splitlines()

# Logo
for e_line, m_line in zip(echo_lines, mind_lines):
    print(colored(e_line, 'cyan') + colored(m_line, 'magenta'))

# Tagline
print(colored("\033[3m\"Detect. Decide. Dominate\"\033[0m", color="black", on_color="on_white"))
# print("\033[3mThis text is italic\033[0m")