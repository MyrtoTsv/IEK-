import java.io.IOException;

public class Accumulator
{
    private int accumulator;
    
    public Accumulator()    //Ο απλουστερος κατασκευαστής - αρχικοποιεί πάντα στο 0
    {
        accumulator = 0;
    }
    
    public Accumulator(int initialValue)  //Ο κατασκευαστής αυτός είναι γενικότερος - αρχικοποιεί σε όποια ακεραια τιμή θέλουμε
    {
        setAccumulator(initialValue);
    }
    
    public void increment()
    {
        accumulator++;
    }
    
    public void incrementBy(int byHow)
    {
        accumulator += byHow;
    }
    
    public void decrement()
    {
        accumulator--;
    }
    
    public void decrementBy(int byHow)
    {
        accumulator -= byHow;
    }
    
    public void setAccumulator(int newValue)
    {
        accumulator = newValue;
    }
    
    public int getAccumulator()
    {
        return accumulator;
    }
    
    public void printAccumulator()
    {
        System.out.println(" Η τρέχουσα τιμή του μετρητή είναι " + getAccumulator());
    }
    
    
    
    public static void main(String [] args)
    {
        Accumulator acc1 = new Accumulator();
        
        System.out.println("Αντικείμενο acc1:\n-------------------------------");
        acc1.setAccumulator(5);
        acc1.printAccumulator();
        acc1.increment();
        acc1.printAccumulator();
        acc1.incrementBy(3);
        acc1.printAccumulator();
        acc1.decrement();
        acc1.printAccumulator();
        acc1.decrementBy(3); 
        acc1.printAccumulator();
        
        System.out.println("\n\nΑντικείμενο acc2:\n-------------------------------");
        Accumulator acc2 = new Accumulator(10);
        acc2.printAccumulator();
        acc2.increment();
        acc2.printAccumulator();
        acc2.incrementBy(3);
        acc2.printAccumulator();
        acc2.decrement();
        acc2.printAccumulator();
        acc2.decrementBy(3); 
        acc2.printAccumulator();
        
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
