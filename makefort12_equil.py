import flow
from flow import FlowProject, directives
import warnings
import shutil
import os
import unyt as u
import mbuild as mb
from subprocess import Popen, PIPE
import glob

warnings.filterwarnings("ignore", category=DeprecationWarning)


class Project(FlowProject):
    pass



if __name__ == "__main__":
    pr = Project()
    for job in pr.find_jobs():
        print(job)

        with job:
            equil_files = sorted(glob.glob('fort.12.equil*'), key=lambda name: int(name[13:]))
            print(equil_files)
            total_steps = 0
            overall_string = ""
            box1l_overall = []
            box2l_overall = [] 
 
            box1e_overall = []
            box2e_overall = []

            box1p_overall = []
            box2p_overall = []

            box1n1_overall = []
            box2n1_overall = []


            for filename in equil_files:
                stage = filename.split(".")[2]
                print("stage is {}".format(stage))
                stage_files = ["fort.12.{}".format(stage)]
                print(stage_files)


                #first finding the total number of cycles done from fort.12.stage file

                initial_lines = 1 #header
                with open(filename, 'r') as fp:
                    for count, line in enumerate(fp):
                        if line.split()[0] == "Initial":
                            initial_lines += 1
                        pass

                print('Total Lines in {}'.format(filename), count + 1)
                total_lines = count+1
                print('Initial lines are', initial_lines)
                actual_lines = total_lines - initial_lines
                actual_steps = int(actual_lines/2)
                print("{} has {} steps".format(filename, actual_steps))
                total_steps += actual_steps
                # actual steps = number of steps done in this stage
                # total steps = number of steps done overall
      

         
                #first find the cell lengths
                box1l = []
                box2l = []

                file1= stage_files[0]
                # Using readlines()
                file1 = open(file1, 'r')
                Lines = file1.readlines()
                total_lines = len(Lines)
                i = 1
                box1l = []
                box2l = []
                while i in range(total_lines):
                    line_content = Lines[i].split()

                    next_line_content = Lines[i+1].split()

                    box1l.append(float(line_content[1]))
                    box2l.append(float(next_line_content[1]))
   
                    #print("line_content", line_content)
                    #print("next_line_context", next_line_content)

                    i+=2

      
                box1l_overall.extend(box1l)
                box2l_overall.extend(box2l)
                

                ## now energies

                box1e = []
                box2e = []

                file1= stage_files[0]
                # Using readlines()
                file1 = open(file1, 'r')
                Lines = file1.readlines()
                total_lines = len(Lines)
                i = 1

                while i in range(total_lines):
                    line_content = Lines[i].split()

                    next_line_content = Lines[i+1].split()

                    box1e.append(float(line_content[4]))
                    box2e.append(float(next_line_content[4]))

                    #print("line_content", line_content)
                    #print("next_line_context", next_line_content)

                    i+=2
 
                box1e_overall.extend(box1e)
                box2e_overall.extend(box2e)


                ## now pressures

                box1p = []
                box2p = []

                file1= stage_files[0]
                # Using readlines()
                file1 = open(file1, 'r')
                Lines = file1.readlines()
                total_lines = len(Lines)
                i = 1

                while i in range(total_lines):
                    line_content = Lines[i].split()

                    next_line_content = Lines[i+1].split()

                    box1p.append(float(line_content[5]))
                    box2p.append(float(next_line_content[5]))

                    #print("line_content", line_content)
                    #print("next_line_context", next_line_content)

                    i+=2

                box1p_overall.extend(box1e)
                box2p_overall.extend(box2e)

         
                

                ## now molecules


                file1= stage_files[0]
                # Using readlines()
                file1 = open(file1, 'r')
                Lines = file1.readlines()
                total_lines = len(Lines)
                i = 1
                box1n1 = []
                box2n1 = []

                while i in range(total_lines):
                    line_content = Lines[i].split()

                    next_line_content = Lines[i+1].split()

                    box1n1.append(int(line_content[-1]))
                    box2n1.append(int(next_line_content[-1]))

                    i+=2


                box1n1_overall.extend(box1n1)
                box2n1_overall.extend(box2n1)
              
            print("job {} has total {} equil steps".format(job, total_steps))

 
            for i in range(total_steps):
                overall_string += "{:.10f} {:.10f} {:.10f} {:.10f} {:.10f} {}\n".format(box1l_overall[i], box1l_overall[i], box1l_overall[i], box1e_overall[i], box1p_overall[i], box1n1_overall[i])
                overall_string += "{:.10f} {:.10f} {:.10f} {:.10f} {:.10f} {}\n".format(box2l_overall[i], box2l_overall[i], box2l_overall[i], box2e_overall[i], box2p_overall[i], box2n1_overall[i])

            #print(overall_string)
            #open text file
            text_file = open(job.ws+"/overallfort.12.equil", "w")
 
            #write string to file
            text_file.write(overall_string)
 
            #close file
            text_file.close()
            
        #if job.doc.num_equil_replicates == 8:
        #    job.doc.num_equil_replicates = 499
    pr.main()

