import java.io.IOException;

public class Triangle
{
   private int side_1, side_2, side_3;
   /**
    * Constructors for objects of class Triangle
    */
   
   public Triangle()
   {
        setSides(1, 1, 1);
   }
   
   public Triangle(int side_1)
   {
        setSides(side_1, 1, 1);
    }
    
    public Triangle(int side_1, int side_2)
    {
        setSides(side_1, side_2, 1);
    }
    
    public Triangle(int side_1, int side_2, int side_3)
    {
        setSides(side_1, side_2, side_3);
    }
    
    public void setSide_1(int side_1)
    {
        this.side_1 = side_1;
    }
    
    public void setSide_2(int side_2)
    {
        this.side_2 = side_2;
    }
    
    public void setSide_3(int side_3)
    {
        this.side_3 = side_3;
    }
    
    public void setSides(int side_1, int side_2, int side_3)
    {
      setSide_1(side_1);
      setSide_2(side_2);
      setSide_3(side_3);
    }
    
    public int getSide_1()
    {
        return side_1;
    }
    
    public int getSide_2()
    {
        return side_2;
    }
    
    public int getSide_3()
    {
        return side_3;
    }
    
    public void printSides()
    {
        System.out.println("Η πρώτη πλευρά έχει μήκος:\t" + getSide_1() + ",\n" 
                            + "η δευτερη πλευρά έχει μήκος:\t" + getSide_2() + ",\n" + 
                            "και η τρίτη πλευρά έχει μήκος:\t" + getSide_3() + ".\n\n");
    }
       
    public static void main (String args[])
    {
        Triangle tr1 = new Triangle();
        tr1.printSides();
        
        Triangle tr2 = new Triangle(2);
        tr2.printSides();
        
        Triangle tr3 = new Triangle(2, 3);
        tr3.printSides();
        
        Triangle tr4 = new Triangle(2, 3, 4);
        tr4.printSides();
                        
        //Wait for an ENTER to proceed
        System.out.println("Press ENTER to continue...");
        try 
        {
            int key = System.in.read();
        }
        catch (IOException e)
        {
            System.out.println("Error");
        }
    }
}