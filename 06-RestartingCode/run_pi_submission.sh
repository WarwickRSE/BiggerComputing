#!/bin/bash


#delete the cache files
rm -i pi_estimate.txt
rm -i pi_estimate_rng.json


# submit first job, capturing the id
id1=$(sbatch --wrap="python3 pi.py" | cut -d " " -f 4)
echo Submitted first job with id $id1
# submit second job, ditto
id2=$(sbatch --dependency=afternotok:$id1 --wrap="python3 pi.py" | cut -d " " -f 4)
echo Submitted second job with id $id2
# submit thrid job. This will never run, because the second one should finish cleanly
#
id3=$(sbatch --dependency=afternotok:$id2 --wrap="python3 pi.py" | cut -d " " -f 4)
echo Submitted third job with id $id3

echo "You should cancel job 3 using  \` scancel $id3\`"
