import argparse
import sys

def process_wordlist(input_file, output_file, custom_pass, interval):
    try:
        count = 0
        inserted_count = 0
        
        # Open in streaming mode to handle massive files safely
        with open(input_file, 'r', encoding='utf-8', errors='ignore') as infile, \
             open(output_file, 'w', encoding='utf-8') as outfile:
            
            for line in infile:
                outfile.write(line)
                count += 1
                
                if count % interval == 0:
                    outfile.write(custom_pass + '\n')
                    inserted_count += 1
                    
        print(f"[+] Success! Processed {count} lines.")
        print(f"[+] Inserted '{custom_pass}' {inserted_count} times.")
        print(f"[+] Output saved to: {output_file}")

    except FileNotFoundError:
        print(f"[-] Error: Input file '{input_file}' not found.")
        sys.exit(1)
    except Exception as e:
        print(f"[-] An error occurred: {e}")
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(
        description="Wordlist Injector - Insert custom strings into wordlists at regular intervals."
    )
    parser.add_argument("-i", "--input", required=True, help="Path to source wordlist")
    parser.add_argument("-o", "--output", required=True, help="Path to output wordlist")
    parser.add_argument("-p", "--password", required=True, help="Custom password/string to insert")
    parser.add_argument("-n", "--interval", type=int, required=True, help="Line interval (e.g., 2)")

    args = parser.parse_args()
    process_wordlist(args.input, args.output, args.password, args.interval)

if __name__ == "__main__":
    main()