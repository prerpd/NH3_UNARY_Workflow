import signac
import flow
from flow import FlowProject
import warnings

warnings.filterwarnings("ignore", category=DeprecationWarning)
class Project(FlowProject):
    pass
if __name__ == "__main__":
    pr = Project()
    for job in pr.find_jobs():
        print(job, job.sp.T, job.sp.seed)
        #if job.doc.equil_replicates_done > 1:
        #    job.doc.equil_replicates_done = 100
    pr.main()







