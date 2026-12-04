from common import input_as_lines

barcodes = input_as_lines(__file__)

def find_shortest_wavelength(barcode: str) -> int:
    # Try each possible wavelength starting with the shortest
    for wavelength in range(1, len(barcode) + 1):
        wave = ['?'] * wavelength

        # Put every known character at its position in the candidate wave
        for index, char in enumerate(barcode):
            if char == '?':
                continue

            # A conflicting character means this wavelength is invalid
            pos_in_wave = index % wavelength
            if wave[pos_in_wave] not in ('?', char):
                break
            wave[pos_in_wave] = char
        else:
            # No conflict was found, so this is the shortest valid wavelength
            return wavelength

print(sum([find_shortest_wavelength(barcode) for barcode in barcodes]))