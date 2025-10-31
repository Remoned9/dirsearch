#!/usr/bin/env python3
"""
Sticker Design Helper Tool
Helps calculate dimensions and create specifications for print-ready stickers
"""

import math


class StickerHelper:
    """Helper class for sticker design calculations"""
    
    DPI = 300  # Standard print DPI
    MM_PER_INCH = 25.4
    
    def __init__(self):
        self.bleed_mm = 3
        self.safe_zone_mm = 3
        self.white_border_mm = 2.5
    
    def inches_to_pixels(self, inches):
        """Convert inches to pixels at 300 DPI"""
        return int(inches * self.DPI)
    
    def mm_to_pixels(self, mm):
        """Convert millimeters to pixels at 300 DPI"""
        inches = mm / self.MM_PER_INCH
        return int(inches * self.DPI)
    
    def pixels_to_inches(self, pixels):
        """Convert pixels to inches at 300 DPI"""
        return round(pixels / self.DPI, 2)
    
    def pixels_to_mm(self, pixels):
        """Convert pixels to millimeters at 300 DPI"""
        inches = pixels / self.DPI
        return round(inches * self.MM_PER_INCH, 2)
    
    def calculate_sticker_dimensions(self, size_inches, shape='circle'):
        """
        Calculate all dimensions for a sticker design
        
        Args:
            size_inches: Final sticker size in inches
            shape: 'circle', 'square', or 'custom'
        
        Returns:
            Dictionary with all dimensions
        """
        # Final size
        final_px = self.inches_to_pixels(size_inches)
        
        # With bleed
        bleed_px = self.mm_to_pixels(self.bleed_mm)
        with_bleed_px = final_px + (bleed_px * 2)
        
        # Safe zone (inside cut line)
        safe_zone_px = self.mm_to_pixels(self.safe_zone_mm)
        safe_zone_size_px = final_px - (safe_zone_px * 2)
        
        # Design area (with white border)
        border_px = self.mm_to_pixels(self.white_border_mm)
        design_area_px = final_px - (border_px * 2)
        
        return {
            'final_size': {
                'inches': size_inches,
                'pixels': final_px,
                'mm': round(size_inches * self.MM_PER_INCH, 2)
            },
            'with_bleed': {
                'inches': self.pixels_to_inches(with_bleed_px),
                'pixels': with_bleed_px,
                'mm': self.pixels_to_mm(with_bleed_px)
            },
            'safe_zone': {
                'inches': self.pixels_to_inches(safe_zone_size_px),
                'pixels': safe_zone_size_px,
                'mm': self.pixels_to_mm(safe_zone_size_px)
            },
            'design_area': {
                'inches': self.pixels_to_inches(design_area_px),
                'pixels': design_area_px,
                'mm': self.pixels_to_mm(design_area_px)
            },
            'bleed_amount': {
                'mm': self.bleed_mm,
                'pixels': bleed_px
            },
            'border_amount': {
                'mm': self.white_border_mm,
                'pixels': border_px
            }
        }
    
    def calculate_sheet_layout(self, sticker_size_inches, sheet_type='A4'):
        """
        Calculate how many stickers fit on a sheet
        
        Args:
            sticker_size_inches: Size of each sticker in inches
            sheet_type: 'A4' or 'Letter'
        
        Returns:
            Dictionary with layout information
        """
        # Sheet dimensions
        if sheet_type.upper() == 'A4':
            sheet_width_mm = 210
            sheet_height_mm = 297
        else:  # Letter
            sheet_width_mm = 215.9  # 8.5 inches
            sheet_height_mm = 279.4  # 11 inches
        
        # Convert to pixels
        sheet_width_px = self.mm_to_pixels(sheet_width_mm)
        sheet_height_px = self.mm_to_pixels(sheet_height_mm)
        
        # Margins (5mm on each side)
        margin_px = self.mm_to_pixels(5)
        printable_width_px = sheet_width_px - (margin_px * 2)
        printable_height_px = sheet_height_px - (margin_px * 2)
        
        # Sticker size with spacing
        sticker_px = self.inches_to_pixels(sticker_size_inches)
        spacing_px = self.mm_to_pixels(8)  # 8mm spacing between stickers
        sticker_with_spacing_px = sticker_px + spacing_px
        
        # Calculate how many fit
        columns = int(printable_width_px / sticker_with_spacing_px)
        rows = int(printable_height_px / sticker_with_spacing_px)
        total_stickers = columns * rows
        
        return {
            'sheet_type': sheet_type,
            'sheet_dimensions': {
                'width_mm': sheet_width_mm,
                'height_mm': sheet_height_mm,
                'width_px': sheet_width_px,
                'height_px': sheet_height_px
            },
            'printable_area': {
                'width_px': printable_width_px,
                'height_px': printable_height_px
            },
            'layout': {
                'columns': columns,
                'rows': rows,
                'total_stickers': total_stickers,
                'sticker_size_inches': sticker_size_inches,
                'spacing_mm': 8
            }
        }
    
    def print_sticker_specs(self, size_inches, shape='circle'):
        """Print formatted sticker specifications"""
        specs = self.calculate_sticker_dimensions(size_inches, shape)
        
        print(f"\n{'='*60}")
        print(f"STICKER SPECIFICATIONS - {size_inches}\" {shape.upper()}")
        print(f"{'='*60}\n")
        
        print("CANVAS SIZE (with bleed):")
        print(f"  {specs['with_bleed']['pixels']} x {specs['with_bleed']['pixels']} pixels")
        print(f"  {specs['with_bleed']['inches']}\" x {specs['with_bleed']['inches']}\"")
        print(f"  {specs['with_bleed']['mm']} x {specs['with_bleed']['mm']} mm\n")
        
        print("FINAL CUT SIZE:")
        print(f"  {specs['final_size']['pixels']} x {specs['final_size']['pixels']} pixels")
        print(f"  {specs['final_size']['inches']}\" x {specs['final_size']['inches']}\"")
        print(f"  {specs['final_size']['mm']} x {specs['final_size']['mm']} mm\n")
        
        print("SAFE ZONE (keep important elements inside):")
        print(f"  {specs['safe_zone']['pixels']} x {specs['safe_zone']['pixels']} pixels")
        print(f"  {specs['safe_zone']['inches']}\" x {specs['safe_zone']['inches']}\"")
        print(f"  {specs['safe_zone']['mm']} x {specs['safe_zone']['mm']} mm\n")
        
        print("DESIGN AREA (with white border):")
        print(f"  {specs['design_area']['pixels']} x {specs['design_area']['pixels']} pixels")
        print(f"  {specs['design_area']['inches']}\" x {specs['design_area']['inches']}\"")
        print(f"  {specs['design_area']['mm']} x {specs['design_area']['mm']} mm\n")
        
        print("SETTINGS:")
        print(f"  Resolution: {self.DPI} DPI")
        print(f"  Bleed: {self.bleed_mm}mm ({specs['bleed_amount']['pixels']} pixels)")
        print(f"  White Border: {self.white_border_mm}mm ({specs['border_amount']['pixels']} pixels)")
        print(f"  Safe Zone: {self.safe_zone_mm}mm\n")
        
        print("LAYER STRUCTURE:")
        print("  1. Background (transparent)")
        print("  2. Main artwork")
        print("  3. Outline (3-5px)")
        print("  4. White border")
        print("  5. Cut line (red, 1px)\n")
        
        print(f"{'='*60}\n")
    
    def print_sheet_layout(self, sticker_size_inches, sheet_type='A4'):
        """Print formatted sheet layout information"""
        layout = self.calculate_sheet_layout(sticker_size_inches, sheet_type)
        
        print(f"\n{'='*60}")
        print(f"SHEET LAYOUT - {sheet_type} with {sticker_size_inches}\" stickers")
        print(f"{'='*60}\n")
        
        print(f"SHEET SIZE:")
        print(f"  {layout['sheet_dimensions']['width_mm']} x {layout['sheet_dimensions']['height_mm']} mm")
        print(f"  {layout['sheet_dimensions']['width_px']} x {layout['sheet_dimensions']['height_px']} pixels\n")
        
        print(f"PRINTABLE AREA (with 5mm margins):")
        print(f"  {layout['printable_area']['width_px']} x {layout['printable_area']['height_px']} pixels\n")
        
        print(f"LAYOUT:")
        print(f"  Columns: {layout['layout']['columns']}")
        print(f"  Rows: {layout['layout']['rows']}")
        print(f"  Total stickers per sheet: {layout['layout']['total_stickers']}")
        print(f"  Spacing between stickers: {layout['layout']['spacing_mm']}mm\n")
        
        print(f"{'='*60}\n")


def main():
    """Main function with interactive menu"""
    helper = StickerHelper()
    
    print("\n" + "="*60)
    print("STICKER DESIGN HELPER TOOL")
    print("="*60)
    
    while True:
        print("\nWhat would you like to calculate?")
        print("1. Single sticker specifications")
        print("2. Sheet layout (how many stickers fit)")
        print("3. Common sticker sizes quick reference")
        print("4. Custom dimension converter")
        print("5. Exit")
        
        choice = input("\nEnter choice (1-5): ").strip()
        
        if choice == '1':
            try:
                size = float(input("\nEnter sticker size in inches (e.g., 3): "))
                shape = input("Enter shape (circle/square/custom) [circle]: ").strip().lower() or 'circle'
                helper.print_sticker_specs(size, shape)
            except ValueError:
                print("Invalid input. Please enter a number.")
        
        elif choice == '2':
            try:
                size = float(input("\nEnter sticker size in inches (e.g., 2): "))
                sheet = input("Enter sheet type (A4/Letter) [A4]: ").strip().upper() or 'A4'
                helper.print_sheet_layout(size, sheet)
            except ValueError:
                print("Invalid input. Please enter a number.")
        
        elif choice == '3':
            print("\n" + "="*60)
            print("COMMON STICKER SIZES AT 300 DPI")
            print("="*60 + "\n")
            
            sizes = [1, 1.5, 2, 2.5, 3, 4, 5, 6]
            for size in sizes:
                px = helper.inches_to_pixels(size)
                mm = round(size * helper.MM_PER_INCH, 1)
                print(f"{size}\" = {px} x {px} pixels = {mm} x {mm} mm")
            
            print("\nSTANDARD SHEET SIZES:")
            print("A4: 2480 x 3508 pixels (210 x 297 mm)")
            print("Letter: 2550 x 3300 pixels (8.5 x 11 inches)")
            print()
        
        elif choice == '4':
            print("\nConvert:")
            print("1. Inches to pixels")
            print("2. MM to pixels")
            print("3. Pixels to inches")
            print("4. Pixels to MM")
            
            conv_choice = input("Enter choice (1-4): ").strip()
            
            try:
                if conv_choice == '1':
                    inches = float(input("Enter inches: "))
                    print(f"{inches}\" = {helper.inches_to_pixels(inches)} pixels at 300 DPI")
                elif conv_choice == '2':
                    mm = float(input("Enter millimeters: "))
                    print(f"{mm}mm = {helper.mm_to_pixels(mm)} pixels at 300 DPI")
                elif conv_choice == '3':
                    px = float(input("Enter pixels: "))
                    print(f"{px} pixels = {helper.pixels_to_inches(px)}\" at 300 DPI")
                elif conv_choice == '4':
                    px = float(input("Enter pixels: "))
                    print(f"{px} pixels = {helper.pixels_to_mm(px)}mm at 300 DPI")
            except ValueError:
                print("Invalid input. Please enter a number.")
        
        elif choice == '5':
            print("\nHappy sticker making! 🎨✂️\n")
            break
        
        else:
            print("Invalid choice. Please enter 1-5.")


if __name__ == "__main__":
    main()
