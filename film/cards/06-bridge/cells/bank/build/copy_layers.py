"""Copies the masks and mattes of the 192 shared frames into layers/ (small, committed) so the chain verifier can run from the cell folder."""
import shutil, os
CARD='/home/user/in-other-worlds/film/cards/06-bridge/'
for d in ('mask','matte'):
    os.makedirs(CARD+'cells/bank/layers/'+d,exist_ok=True)
    for f in range(1,193):
        for k in 'LR': shutil.copyfile(CARD+'sources/bank/%s/%04d%s.png'%(d,f,k),CARD+'cells/bank/layers/%s/%04d%s.png'%(d,f,k))
