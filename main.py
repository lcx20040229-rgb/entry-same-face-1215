import os,sys
ENTRY="""SAME FACE:locks verbatim;edit [slots] only.
FACE Mira,32:long oval,narrow jaw,high cheeks;almond hazel eyes 1-eye apart,left squint;straight low brows;narrow straight nose,round tip;full lower/thin upper lip,left dimple;olive porous skin,nose freckles,2mm mole under R eye;center-part black jaw bob,straight hairline,silver L-temple streak.
STYLE+LIGHT:photoreal,85mm f/2.8;teal/amber/cream only;grain,matte skin,no sheen;key soft window cam-left 45deg 3200K;rim back-right 5600K on hair/jaw;low contrast,lifted blacks.
TEMPLATE:[FACE]+[STYLE+LIGHT]+[POSE=3/4,gaze lens]+[WARDROBE=rust turtleneck]+[CAMERA=85mm head/shoulders]+[SCENE=cream wall].Swap slots only;new face=swap FACE.
3 SCENES,same locks:1)rainy cafe,seated turned 2)teal station,arms crossed,camel coat,waist-up 3)cream studio,tilt,closed-lip laugh,black crewneck,close crop.
CHECK FAIL=regen:mole+streak?eye-gap/squint/jaw/brow/nose/lip same?key left-warm,rim right-cool?teal/amber/cream only?matte grain not gloss?hands/ears ok?"""
def main():
    out=sys.argv[1] if len(sys.argv)>1 else "/output/entry.txt"
    assert 1<=len(ENTRY)<=1000,len(ENTRY)
    d=os.path.dirname(out)
    if d:os.makedirs(d,exist_ok=True)
    open(out,"w",encoding="utf-8").write(ENTRY)
    print(len(ENTRY))
if __name__=="__main__":main()
