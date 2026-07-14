{% extends base_script %}
{% block project_header %}
#SBATCH -t 24:00:00
#SBATCH --partition=agsmall
module purge
module load intel/2019/update1
module load mkl
module load fftw
module load conda
conda --version
source activate /home/siepmann/prern003/.conda/envs/mosdef23
#source activate litfsi37
date >> execution.log
{{ super() }}
{% endblock %}

