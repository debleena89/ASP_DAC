import re
import argparse
import os
import base64
import datetime
import json
import openai

# Load environment variables from .env file
#load_dotenv()
#SECRET_KEY = os.getenv('OPENAI_API_KEY')
#client = OpenAI(api_key=SECRET_KEY)

def extract_state_blocks(file_path):
    state_blocks = {}
    current_state = None
    collecting = False
    collecting_cx = False
    block_lines = []
    matched_string = []
    stripped_test = None
    stripped_test_cx = None
    line_split = None
    line_split_cx = None
    ass_prop = []
    ass_prop_cx = []
    flag = False
    pattern = r'(\w+)\.inst\.(\w+)'
    with open(file_path, 'r') as file:
          
        
        for line in file:
            stripped = line.strip()

            # Detect start of a state block
            
            match_result = re.search("RESULTS", stripped)
            
            if not match_result and not flag:                
                continue
            #print("match_result")    
            flag = True    
            match = re.search(pattern,stripped)    
            
           # print(match.group)
            if re.search(pattern, stripped) and re.search("proven",stripped) and flag:
               
               strip_word = stripped.strip()
                 #print(strip_word[2])
            
               matched_string = match.group()
               line_split = matched_string.split('.')
               #print("Matched string:", line_split[2])
               
               with open('assertion_L1_bus_interface_Passed.sva', 'r') as file1:
                 for line in file1:                     
                     stripped_test = line.strip()
                     match_string = re.match('property '+line_split[2][:-6],stripped_test)
                     if ('property '+line_split[2][:-6]+";" == stripped_test):
                         
                         prop_line = []       
                         collecting = True
                     if collecting:                          
                          prop_line.append(line)
                          #print("hi", stripped_test)
                          if stripped_test == 'endproperty':  
                              collecting = False
                              #print(prop_line)
                              #print("hi", stripped_test)
                              ass_prop = prop_line[:]
                                
                              with open("assertion_Arithmetic_passed", "a") as f1:
                                    
                                   for  lines in ass_prop:
                                        print(lines)
                                        f1.write(lines)
                              ass_prop = []
                              prop_line = []    
                     #print(f"\n=== State: {state} ===")
                       #print(lines)  
            
            
            if re.search(pattern, stripped) and re.search("cex",stripped) and flag:
                    #print("cex found",stripped)
                # print("Match found..............!", stripped)
                    strip_word_cx = stripped.strip()
                 #print(strip_word[2])
                 #if match:
                    matched_string_cx = match.group()
                    line_split_cx = matched_string_cx.split('.')
               #print("Matched string:", line_split[2])
               
                    with open('assertion_L1_bus_interface_Passed.sva', 'r') as file2:
                      for line in file2:  
                                            
                        stripped_test_cx = line.strip()
                        match_string_cx = re.search('property '+line_split_cx[2][:-6],stripped_test_cx)
                        #print(match_string_cx)
                        if ('property '+line_split_cx[2][:-6] + ";" == stripped_test_cx):
                     #      print("here it is")
                           prop_line_cx = []       
                           collecting = True
                        if collecting:
                           prop_line_cx.append(line)
                           if stripped_test_cx == 'endproperty':  
                              collecting = False
                              #print("hi",prop_line_cx)
                              ass_prop_cx = prop_line_cx[:]
                              with open("assertion_Arithmetic_failed", "a") as f2:
                                    
                                   for lines in ass_prop_cx:
                                        f2.write(lines)   
                              ass_prop_cx = []    
                              prop_line_cx = []      
                    
                           
                    
                     
            continue

            



# Example usage
if __name__ == "__main__":
    file_path = "result_ArithmeticM"
    extract_state_blocks(file_path)
    #for block in blocks:
    #    lines = blocks.splitlines()
    #for line in lines:
     #   print(line)
    #rtl_state = ""
    #print(blocks)
    #pattern = r'\b\w+\.inst\.\w+'

    #matches = re.findall(pattern, file_path)

    #for m in matches:
     # print(m)
    #log = ""
    #for state, lines in blocks.items():
        #print(f"\n=== State: {state} ===")
       # print("".join(lines)) 
       
     #   rtl_state="".join(lines)
        #print(m)
      #  response = getResponse("assertionPrompt.txt", rtl_state)
      #  log = log + response
        
        #print("it returns: ",response) 
#    with open("assertion_L1_bus_v2", "w") as f:
 #       f.write(log)
        #print(blocks.items())
        #print("-----------------------------------------------------------------------\n")
