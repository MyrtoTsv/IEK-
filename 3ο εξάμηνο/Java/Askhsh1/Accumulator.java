public class Accumulator
{
    private int accumulator;
    /**
    * Constructor for objects of class Accumulator
    */
   public Accumulator() // Ο απλούστερος κατασκευαστής - αρχικοποιεί πάντα στο 0
   {
       accumulator = 0;
   }    
   
   public Accumulator(int initialValue) // Ο κατασκευαστής αυτός είναι γενικότερος - αρχικοποιεί σε όποια ακέραια τιμή θέλουμε
   {
       accumulator = initialValue;
   }
   /**
   * Methods for objects of class Accumulator
   */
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
       System.out.println("Η τρέχουσα τιμή του μετρητή είναι: " + accumulator);
   }
   
   //main method
   public static void main(String[] args)
   {
       //prwtos constructor
       Accumulator acc1 = new Accumulator();
       //deuteros constructor
       Accumulator acc2 = new Accumulator(
       
       System.out.println("Antikeimeno acc1:\n-----------------------");
       acc1.setAccumulator(5);
       acc1.printAccumulator();
       acc1.increment();
       
       
       
   
   
   
   
   
   
   
}