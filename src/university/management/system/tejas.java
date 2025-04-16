package university.management.system;

import javax.swing.*;
import java.awt.*;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;

public class tejas extends JFrame implements ActionListener {
    tejas() {
        // Background Image
        ImageIcon i1 = new ImageIcon(ClassLoader.getSystemResource("icon/tejas.jpg"));
        Image i2 = i1.getImage().getScaledInstance(1500, 750, Image.SCALE_DEFAULT);
        ImageIcon i3 = new ImageIcon(i2);
        JLabel img = new JLabel(i3);
        add(img);

        // Welcome Text Panel
        JPanel welcomePanel = new JPanel();
        welcomePanel.setLayout(new BorderLayout());
        welcomePanel.setOpaque(false); // Transparent Panel

        JLabel welcomeLabel = new JLabel("Welcome to University Management System", SwingConstants.CENTER);
        welcomeLabel.setFont(new Font("Serif", Font.BOLD | Font.ITALIC, 42));
        welcomeLabel.setForeground(new Color(255,255,255)); // Gold Color

        // Adding Drop Shadow Effect using HTML
        welcomeLabel.setText("<html><div style='text-shadow: 2px 2px 5px black;'>Welcome to University Management System</div></html>");

        welcomePanel.add(welcomeLabel, BorderLayout.CENTER);
        img.setLayout(new BorderLayout());
        img.add(welcomePanel, BorderLayout.CENTER);

        // Menu Bar
        JMenuBar mb = new JMenuBar();

        // New Information
        JMenu newInfo = new JMenu("New Information");
        newInfo.setForeground(Color.black);
        mb.add(newInfo);

        JMenuItem facultyinfo = new JMenuItem("New Faculty Information");
        facultyinfo.setBackground(Color.white);
        newInfo.add(facultyinfo);

        JMenuItem studentinfo = new JMenuItem("New Student Detail");
        studentinfo.setBackground(Color.white);
        newInfo.add(studentinfo);

        // View Details
        JMenu detail = new JMenu("View Details");
        detail.setForeground(Color.BLACK);
        mb.add(detail);

        JMenuItem facultyDetail = new JMenuItem("View Faculty Details");
        facultyDetail.setBackground(Color.white);
        detail.add(facultyDetail);

        JMenuItem studentDetail = new JMenuItem("View Student Detail");
        studentDetail.setBackground(Color.white);
        detail.add(studentDetail);

        // Leave
        JMenu leave = new JMenu("Leave Detail");
        leave.setForeground(Color.BLACK);
        mb.add(leave);

        JMenuItem facultyLeave = new JMenuItem("Faculty Leave");
        facultyLeave.setBackground(Color.white);
        leave.add(facultyLeave);

        JMenuItem studentLeave = new JMenuItem("Student Leave");
        studentLeave.setBackground(Color.white);
        leave.add(studentLeave);

        // Apply Leave
        JMenu leaveDetails = new JMenu("Apply Leave");
        leaveDetails.setForeground(Color.BLACK);
        mb.add(leaveDetails);

        JMenuItem facultyLeaveDetail = new JMenuItem("Faculty Leave Detail");
        facultyLeaveDetail.setBackground(Color.white);
        leaveDetails.add(facultyLeaveDetail);

        JMenuItem studentLeaveDetail = new JMenuItem("Student Leave Detail");
        studentLeaveDetail.setBackground(Color.white);
        leaveDetails.add(studentLeaveDetail);

        // Examination
        JMenu exam = new JMenu("Examination");
        exam.setForeground(Color.BLACK);
        mb.add(exam);

        JMenuItem examination = new JMenuItem("Examination Result");
        examination.setBackground(Color.white);
        exam.add(examination);

        JMenuItem enterMarks = new JMenuItem("Enter Marks");
        enterMarks.setBackground(Color.white);
        exam.add(enterMarks);

        // Update Info
        JMenu updateInfo = new JMenu("Update Detail");
        updateInfo.setForeground(Color.BLACK);
        mb.add(updateInfo);

        JMenuItem updateFacultyInfo = new JMenuItem("Update Faculty Details");
        updateFacultyInfo.setBackground(Color.white);
        updateInfo.add(updateFacultyInfo);

        JMenuItem updateStudentInfo = new JMenuItem("Update Student Details");
        updateStudentInfo.setBackground(Color.white);
        updateInfo.add(updateStudentInfo);

        // Fees
        JMenu fee = new JMenu("Fee Details");
        fee.setForeground(Color.BLACK);
        mb.add(fee);

        JMenuItem feeStructure = new JMenuItem("Fee Structure");
        feeStructure.setBackground(Color.white);
        fee.add(feeStructure);

        JMenuItem feeForm = new JMenuItem("Student Fee Form");
        feeForm.setBackground(Color.white);
        fee.add(feeForm);

        // Utility
        JMenu utility = new JMenu("Utility");
        utility.setForeground(Color.BLACK);
        mb.add(utility);

        JMenuItem calculator = new JMenuItem("Calculator");
        calculator.setBackground(Color.white);
        calculator.addActionListener(this);
        utility.add(calculator);

        JMenuItem notepad = new JMenuItem("Notepad");
        notepad.setBackground(Color.white);
        notepad.addActionListener(this);
        utility.add(notepad);

        // About
        JMenu about = new JMenu("About");
        about.setForeground(Color.black);
        mb.add(about);

        JMenuItem aboutItem = new JMenuItem("About");
        aboutItem.setBackground(Color.white);
        about.add(aboutItem);

        // Exit
        JMenu exit = new JMenu("Exit");
        exit.setForeground(Color.black);
        mb.add(exit);

        JMenuItem exitItem = new JMenuItem("Exit");
        exitItem.setBackground(Color.white);
        exitItem.addActionListener(this);
        exit.add(exitItem);

        setJMenuBar(mb);
        setSize(1540, 850);
        setVisible(true);
    }

    @Override
    public void actionPerformed(ActionEvent e) {
        String sm = e.getActionCommand();
        if (sm.equals("Exit")) {
            System.exit(15);
        } else if (sm.equals("Calculator")) {
            try {
                Runtime.getRuntime().exec("calc.exe");
            } catch (Exception ex) {
                ex.printStackTrace();
            }
        } else if (sm.equals("Notepad")) {
            try {
                Runtime.getRuntime().exec("notepad.exe");
            } catch (Exception ex) {
                ex.printStackTrace();
            }
        }
    }

    public static void main(String[] args) {
        new tejas();
    }
}
