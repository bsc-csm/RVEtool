#!/bin/bash

SLURM_QOS=""
SLURM_ACCOUNT=""
NUM_NODES=""
EXEC_TIME=""
ENV_FILE=""
EXPERIMENTS_DIR=""
EXECUTION_DIR=""

print_usage() {
    echo "Usage: $0 [options]"
    echo "Options:"
    echo "  --env, -e <env_file.sh>         Path to environment script"
    echo "  --nodes, -n <slurm>             Number of nodes"
    echo "  --time, -t <exec_time>          Execution time"
    echo "  --qos, -q <slurm_qos>           SLURM QoS"
    echo "  --account, -a <slurm_account>   SLURM account"
    echo "  --experiments-dir, -doe <dir>   Path to experiments directory"
    echo "  --execution-dir, -o <dir>       Path to execution directory"
    exit 1
}

while [[ "$#" -gt 0 ]]; do
    case $1 in
        --env=*|-e=*) ENV_FILE="${1#*=}"; shift ;;
        --nodes=*|-n=*) NUM_NODES="${1#*=}"; shift ;;
        --time=*|-t=*) EXEC_TIME="${1#*=}"; shift ;;
        --qos=*|-q=*) SLURM_QOS="${1#*=}"; shift ;;
        --account=*|-a=*) SLURM_ACCOUNT="${1#*=}"; shift ;;
        --experiments-dir=*|-d=*) EXPERIMENTS_DIR="${1#*=}"; shift ;;
        --execution-dir=*|-o=*) EXECUTION_DIR="${1#*=}"; shift ;;
        --env|-e) ENV_FILE="$2"; shift 2 ;;
        --nodes|-n) NUM_NODES="$2"; shift 2 ;;
        --time|-t) EXEC_TIME="$2"; shift 2 ;;
        --qos|-q) SLURM_QOS="$2"; shift 2 ;;
        --account|-a) SLURM_ACCOUNT="$2"; shift 2 ;;
        --experiments-dir|-doe) EXPERIMENTS_DIR="$2"; shift 2 ;;
        --execution-dir|-o) EXECUTION_DIR="$2"; shift 2 ;;
        *) echo "Unknown option: $1" >&2; print_usage ;;
    esac
done

if [[ -z "$ENV_FILE" || -z "$NUM_NODES" || -z "$EXEC_TIME" || -z "$SLURM_QOS" || -z "$SLURM_ACCOUNT" || -z "$EXPERIMENTS_DIR" || -z "$EXECUTION_DIR" ]]; then
    echo "Error: Missing required parameters."
    print_usage
    exit 1
fi

SCRIPT_DIR=$( cd -- "$( dirname -- "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )
echo "Loading environment..."
source $ENV_FILE
# shellcheck disable=SC2164
echo "Submitting DoE with COMPSs..."
enqueue_compss --project_name=$SLURM_ACCOUNT --keep_workingdir --shutdown_in_node_failure=true --log_dir=$EXECUTION_DIR --worker_working_dir=$EXECUTION_DIR \
	       --scheduler=es.bsc.compss.scheduler.orderstrict.fifo.FifoTS \
	       --qos=$SLURM_QOS \
	       --exec_time=$EXEC_TIME \
	       --pythonpath=$SCRIPT_DIR:$PYTHONPATH \
	       --num_nodes=$NUM_NODES \
               --worker_in_master_cpus=$ALYA_PPN \
               $SCRIPT_DIR/workflow_doe_micro.py $EXPERIMENTS_DIR

echo Done!
