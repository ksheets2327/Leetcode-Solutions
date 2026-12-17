
awk '
    {
        for (i = 1; i <=NF; i++){
            if (NR == 1){
                a[i] = $i
            } else {
                a[i] = a[i] " " $i
            }
            cols=NF
        
        }
    }
    
    END{
        for (i=1;i<=cols;i++){
            print a[i]
        }
    }
' file.txt
